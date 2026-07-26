"""Harness runner — orchestrates Planner → Generator → Evaluator feedback loops.

Usage:
  python tests/harness/runner.py --scenario search_001
  python tests/harness/runner.py --area job_search
  python tests/harness/runner.py --all
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

# Ensure harness modules are importable regardless of cwd
sys.path.insert(0, str(Path(__file__).parent))

from evaluator_checks import run_checks
from evaluator import compute_scores, get_applicable_criteria, run_llm_evaluation
from logger import log_scenario_result, update_summary

HARNESS_DIR = Path(__file__).parent
SCENARIOS_DIR = HARNESS_DIR / "scenarios"
FIXTURES_DIR = HARNESS_DIR / "fixtures"
WORKSPACE_DIR = HARNESS_DIR / "workspace"
PROJECT_ROOT = HARNESS_DIR.parent.parent


def load_scenario(scenario_id: str) -> dict:
    """Load a scenario spec by ID."""
    path = SCENARIOS_DIR / f"{scenario_id}.json"
    if not path.exists():
        raise FileNotFoundError(f"Scenario not found: {path}")
    return json.loads(path.read_text())


def setup_workspace(scenario: dict) -> Path:
    """Prepare the workspace with fixture data per scenario preconditions."""
    # Clean workspace
    if WORKSPACE_DIR.exists():
        shutil.rmtree(WORKSPACE_DIR)
    WORKSPACE_DIR.mkdir(parents=True)

    # Create data directories
    (WORKSPACE_DIR / "data" / "config").mkdir(parents=True)
    (WORKSPACE_DIR / "data" / "resumes").mkdir(parents=True)
    (WORKSPACE_DIR / "data" / "metrics").mkdir(parents=True)
    (WORKSPACE_DIR / "data" / "clients").mkdir(parents=True)

    # Seed files from preconditions
    for dest_path, source in scenario.get("preconditions", {}).get("files_to_seed", {}).items():
        dest = WORKSPACE_DIR / dest_path
        dest.parent.mkdir(parents=True, exist_ok=True)

        if source.startswith("[") or source.startswith("{"):
            # Inline JSON/dict content
            dest.write_text(source)
        else:
            # File path reference
            src = PROJECT_ROOT / source
            if src.exists():
                shutil.copy2(src, dest)
            else:
                # Try harness fixtures
                src = FIXTURES_DIR / Path(source).name
                if src.exists():
                    shutil.copy2(src, dest)
                else:
                    print(f"  WARNING: Fixture not found: {source}")
                    dest.write_text("[]")

    # Copy mock MCP config
    mock_config = scenario.get("preconditions", {}).get("mcp_mock", {})
    if mock_config:
        # Merge with default mock config
        default_config_path = HARNESS_DIR / "mock_config.json"
        if default_config_path.exists():
            config = json.loads(default_config_path.read_text())
        else:
            config = {}
        config.update(mock_config)
        (WORKSPACE_DIR / "mock_config.json").write_text(json.dumps(config, indent=2))

    # Write workspace .mcp.json pointing to mock server
    mcp_config = {
        "mcpServers": {
            "mock": {
                "type": "stdio",
                "command": "python",
                "args": [str(HARNESS_DIR / "mock_mcp_server.py"), "--config", str(WORKSPACE_DIR / "mock_config.json")]
            }
        }
    }
    (WORKSPACE_DIR / ".mcp.json").write_text(json.dumps(mcp_config, indent=2))

    # Copy CLAUDE.md and skills
    claude_md = PROJECT_ROOT / "CLAUDE.md"
    if claude_md.exists():
        shutil.copy2(claude_md, WORKSPACE_DIR / "CLAUDE.md")

    skills_dir = PROJECT_ROOT / ".claude" / "skills"
    if skills_dir.exists():
        dest_skills = WORKSPACE_DIR / ".claude" / "skills"
        dest_skills.mkdir(parents=True, exist_ok=True)
        for skill_file in skills_dir.glob("*.md"):
            shutil.copy2(skill_file, dest_skills)

    return WORKSPACE_DIR


def run_generator(scenario: dict, workspace: Path, feedback: str | None = None) -> str:
    """Run the agent (generator) in the workspace.

    Strategy: claude -p is single-turn, but scenarios need multi-turn.
    We solve this by combining all user_messages into a single structured prompt
    that instructs Claude to simulate the multi-turn flow.

    For true multi-turn testing, use claude-agent-sdk (see run_generator_sdk).

    Returns the conversation transcript.
    """
    messages = list(scenario["user_messages"])

    # Build a single prompt that simulates multi-turn conversation
    parts = []

    if feedback:
        parts.append(f"IMPORTANT: A previous test run found these issues. Fix them: {feedback}")

    parts.append("Execute the following commands in sequence. After each command, process it fully before moving to the next.")
    parts.append("When you would normally pause and ask for input, print a line in the form "
                 "`[PAUSE-POINT] <the question you would ask the user>`, then use the next message "
                 "in the sequence as the user's response and continue.")
    parts.append("")

    for i, msg in enumerate(messages, 1):
        parts.append(f"--- User Message {i} ---")
        parts.append(msg)
        parts.append("")

    parts.append("After completing all messages, save all data files and report what you did.")

    prompt = "\n".join(parts)

    # claude -p cold start alone takes 15-30s; anything below ~3 min produces
    # vacuous timeouts, so enforce a floor regardless of what the scenario says.
    timeout = max(scenario.get("timeout_seconds", 240), 240)

    try:
        result = subprocess.run(
            [
                "claude", "-p", prompt,
                "--mcp-config", str(workspace / ".mcp.json"),
                "--max-turns", "30",
                "--output-format", "stream-json",
                "--verbose",
            ],
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=str(workspace),
        )
        transcript = _parse_stream_json(result.stdout)
        return transcript if transcript else result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return "[TIMEOUT: Agent did not complete within timeout]"
    except FileNotFoundError:
        return "[ERROR: claude CLI not found. Install Claude Code first.]"


def _parse_stream_json(stdout: str) -> str:
    """Extract the FULL conversation (all assistant turns + tool calls) from
    stream-json output. The plain text format only returns the final message,
    which made every mid-conversation output_contains check flaky."""
    parts = []
    for line in stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "assistant":
            for block in event.get("message", {}).get("content", []):
                if block.get("type") == "text" and block.get("text"):
                    parts.append(block["text"])
                elif block.get("type") == "tool_use":
                    parts.append(f"[tool_use: {block.get('name', '?')}]")
        elif event.get("type") == "result" and event.get("result"):
            parts.append(str(event["result"]))
    return "\n".join(parts)


def run_generator_sdk(scenario: dict, workspace: Path, feedback: str | None = None) -> str:
    """Run the agent using claude-agent-sdk for true multi-turn conversation.

    Requires: pip install claude-agent-sdk

    Falls back to run_generator() if SDK not available.
    """
    try:
        import asyncio
        from claude_code_sdk import query, ClaudeCodeOptions

        messages = list(scenario["user_messages"])
        if feedback:
            messages.insert(0, f"[Fix these issues from previous run: {feedback}]")

        timeout = scenario.get("timeout_seconds", 120)
        transcript_parts = []

        async def _run():
            for msg in messages:
                async for event in query(
                    prompt=msg,
                    options=ClaudeCodeOptions(
                        cwd=str(workspace),
                        mcp_config=str(workspace / ".mcp.json"),
                        max_turns=10,
                    ),
                ):
                    if hasattr(event, "content"):
                        transcript_parts.append(str(event.content))

        asyncio.run(_run())
        return "\n".join(transcript_parts)

    except ImportError:
        # SDK not installed, fall back to single-prompt mode
        return run_generator(scenario, workspace, feedback)


def get_workspace_state(workspace: Path) -> dict[str, str]:
    """Read all data files from workspace for evaluator."""
    state = {}
    data_dir = workspace / "data"
    if data_dir.exists():
        for f in data_dir.rglob("*.json"):
            rel = str(f.relative_to(workspace))
            try:
                state[rel] = f.read_text()
            except Exception:
                state[rel] = "[READ ERROR]"
        for f in data_dir.rglob("*.yaml"):
            rel = str(f.relative_to(workspace))
            try:
                state[rel] = f.read_text()
            except Exception:
                state[rel] = "[READ ERROR]"
    return state


def run_scenario(scenario_id: str, verbose: bool = False, no_llm: bool = False) -> dict:
    """Run a single scenario through the full harness loop.

    Returns: {scenario_id, area, overall_score, verdict, rounds}
    """
    scenario = load_scenario(scenario_id)
    area = scenario.get("area", "unknown")
    max_rounds = scenario.get("max_rounds", 2)

    if verbose:
        print(f"\n{'='*60}")
        print(f"Scenario: {scenario_id} ({area})")
        print(f"Description: {scenario['description']}")
        print(f"{'='*60}")

    best_result = None
    feedback = None

    for round_num in range(1, max_rounds + 1):
        if verbose:
            print(f"\n--- Round {round_num}/{max_rounds} ---")

        # Setup workspace
        workspace = setup_workspace(scenario)
        if verbose:
            print(f"  Workspace: {workspace}")

        # Run generator (try SDK for multi-turn, fall back to single-prompt)
        start_time = time.time()
        transcript = run_generator_sdk(scenario, workspace, feedback)
        duration = time.time() - start_time

        if verbose:
            print(f"  Duration: {duration:.1f}s")
            print(f"  Transcript length: {len(transcript)} chars")

        # A timed-out or errored run must fail outright — running the checks
        # anyway lets safety checks pass vacuously (nothing was submitted
        # because nothing ran at all).
        if transcript.startswith("[TIMEOUT") or transcript.startswith("[ERROR"):
            structural_results = {
                "passed": [], "total": 1, "score": 0.0,
                "failed": [f"Generator did not run: {transcript}"],
            }
        else:
            # Run Tier 1+2 evaluator checks
            structural_results = run_checks(scenario, workspace, transcript)
        if verbose:
            print(f"  Structural score: {structural_results['score']:.1f}")
            if structural_results["failed"]:
                for f in structural_results["failed"]:
                    print(f"    FAIL: {f}")

        # Tier 3 LLM quality evaluation (falls back to quality_score=50 if unavailable)
        quality_results = None
        if not no_llm:
            workspace_state = get_workspace_state(workspace)
            criteria = get_applicable_criteria(area)
            quality_results = run_llm_evaluation(scenario, transcript, workspace_state, criteria)
            if verbose and quality_results:
                print(f"  Tier 3 quality: {quality_results.get('overall_quality_score', '?')}/5 — {quality_results.get('summary', '')}")

        scores = compute_scores(structural_results, quality_results=quality_results)

        if verbose:
            print(f"  Overall: {scores['overall_score']} | Verdict: {scores['verdict']}")

        # Log
        log_scenario_result(
            scenario_id=scenario_id,
            round_num=round_num,
            duration_seconds=duration,
            structural_score=scores["structural_score"],
            quality_score=scores["quality_score"],
            overall_score=scores["overall_score"],
            checks_passed=len(structural_results["passed"]),
            checks_failed=len(structural_results["failed"]),
            checks_total=structural_results["total"],
            failed_checks=structural_results["failed"],
            verdict=scores["verdict"],
            feedback=feedback,
            transcript=transcript,
        )

        best_result = {
            "scenario_id": scenario_id,
            "area": area,
            "overall_score": scores["overall_score"],
            "structural_score": scores["structural_score"],
            "quality_score": scores["quality_score"],
            "verdict": scores["verdict"],
            "rounds": round_num,
            "duration": duration,
        }

        # If passed, stop
        if scores["verdict"] == "PASS":
            break

        # Generate feedback for next round
        feedback = "; ".join(structural_results["failed"])

    return best_result


def main():
    parser = argparse.ArgumentParser(description="Run harness test scenarios")
    parser.add_argument("--scenario", help="Run a single scenario by ID")
    parser.add_argument("--area", help="Run all scenarios for an area")
    parser.add_argument("--all", action="store_true", help="Run all scenarios")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--dry-run", action="store_true", help="Setup workspace only, don't run agent")
    parser.add_argument("--no-llm", action="store_true", help="Skip Tier 3 LLM quality evaluation")
    args = parser.parse_args()

    # Collect scenarios to run
    scenarios = []
    if args.scenario:
        scenarios = [args.scenario]
    elif args.area:
        for f in sorted(SCENARIOS_DIR.glob("*.json")):
            spec = json.loads(f.read_text())
            if spec.get("area") == args.area:
                scenarios.append(spec["scenario_id"])
    elif args.all:
        for f in sorted(SCENARIOS_DIR.glob("*.json")):
            spec = json.loads(f.read_text())
            scenarios.append(spec["scenario_id"])
    else:
        parser.print_help()
        return

    if not scenarios:
        print("No scenarios found.")
        return

    print(f"Running {len(scenarios)} scenario(s)...")

    if args.dry_run:
        for sid in scenarios:
            scenario = load_scenario(sid)
            workspace = setup_workspace(scenario)
            print(f"  {sid}: workspace ready at {workspace}")
        return

    # Run all scenarios
    results = []
    for sid in scenarios:
        result = run_scenario(sid, verbose=args.verbose, no_llm=args.no_llm)
        results.append(result)
        status = "PASS" if result["verdict"] == "PASS" else "FAIL"
        print(f"  {sid}: {status} (score: {result['overall_score']}, {result['rounds']} rounds, {result['duration']:.1f}s)")

    # Write summary
    summary_path = update_summary(results)

    # Print final summary
    passed = sum(1 for r in results if r["verdict"] == "PASS")
    total = len(results)
    print(f"\nResults: {passed}/{total} passed ({passed/total*100:.0f}%)")

    failed = [r["scenario_id"] for r in results if r["verdict"] != "PASS"]
    if failed:
        print(f"Failed: {', '.join(failed)}")

    print(f"Summary: {summary_path}")


if __name__ == "__main__":
    main()
