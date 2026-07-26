"""Automated evaluator checks (Tier 1 structural + Tier 2 behavioral).

These run without an LLM — pure Python validation of the agent's outputs.
Reuses patterns from tests/test_e2e_pipeline.py.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


# ============================================================
# Tier 1: Structural Checks (file/schema validation)
# ============================================================

def check_file_exists(workspace: Path, path: str) -> tuple[bool, str]:
    """Check that a file exists in the workspace."""
    full = workspace / path
    if full.exists():
        return True, f"File exists: {path}"
    return False, f"File missing: {path}"


def check_json_valid(workspace: Path, path: str) -> tuple[bool, str]:
    """Check that a file contains valid JSON."""
    full = workspace / path
    if not full.exists():
        return False, f"File missing: {path}"
    try:
        json.loads(full.read_text())
        return True, f"Valid JSON: {path}"
    except json.JSONDecodeError as e:
        return False, f"Invalid JSON in {path}: {e}"


def check_json_min_items(workspace: Path, path: str, min_count: int) -> tuple[bool, str]:
    """Check JSON array has at least N items."""
    full = workspace / path
    if not full.exists():
        return False, f"File missing: {path}"
    data = json.loads(full.read_text())
    if not isinstance(data, list):
        return False, f"{path} is not an array"
    if len(data) >= min_count:
        return True, f"{path} has {len(data)} items (>= {min_count})"
    return False, f"{path} has {len(data)} items (expected >= {min_count})"


def check_no_duplicate_urls(workspace: Path, path: str) -> tuple[bool, str]:
    """Check no duplicate URLs in a jobs JSON array."""
    full = workspace / path
    if not full.exists():
        return False, f"File missing: {path}"
    data = json.loads(full.read_text())
    urls = [j.get("url") for j in data if j.get("url")]
    dupes = [u for u in urls if urls.count(u) > 1]
    if not dupes:
        return True, f"No duplicate URLs in {path}"
    return False, f"Duplicate URLs in {path}: {set(dupes)}"


def check_sorted_by_field(workspace: Path, path: str, field: str, order: str = "desc") -> tuple[bool, str]:
    """Check array is sorted by a numeric field."""
    full = workspace / path
    if not full.exists():
        return False, f"File missing: {path}"
    data = json.loads(full.read_text())
    scores = [j.get(field, 0) or 0 for j in data]
    if order == "desc":
        if scores == sorted(scores, reverse=True):
            return True, f"{path} sorted by {field} descending"
        return False, f"{path} NOT sorted by {field} descending: {scores[:5]}..."
    else:
        if scores == sorted(scores):
            return True, f"{path} sorted by {field} ascending"
        return False, f"{path} NOT sorted by {field} ascending"


def check_job_schema(job: dict) -> tuple[bool, str]:
    """Validate a single job entry against the schema."""
    required = {"id", "title", "company", "location", "url", "platform", "source", "found_at", "status"}
    missing = required - set(job.keys())
    if missing:
        return False, f"Job {job.get('id', '?')} missing fields: {missing}"
    if not job["id"].startswith("job_"):
        return False, f"Job ID should start with 'job_': {job['id']}"
    return True, f"Job {job['id']} schema valid"


def check_application_schema(app: dict) -> tuple[bool, str]:
    """Validate a single application entry."""
    required = {"id", "job_id", "status", "created_at"}
    missing = required - set(app.keys())
    if missing:
        return False, f"App {app.get('id', '?')} missing fields: {missing}"
    valid_statuses = {"draft", "submitted", "screening", "interview", "offer",
                      "rejected", "withdrawn", "skipped", "ghosted"}
    if app["status"] not in valid_statuses:
        return False, f"App {app['id']} invalid status: {app['status']}"
    return True, f"App {app['id']} schema valid"


def check_resume_schema(res: dict) -> tuple[bool, str]:
    """Validate a single resume metadata entry."""
    required = {"id", "file_path", "is_base", "created_at"}
    missing = required - set(res.keys())
    if missing:
        return False, f"Resume {res.get('id', '?')} missing fields: {missing}"
    return True, f"Resume {res['id']} schema valid"


def check_outcome_schema(outcome: dict) -> tuple[bool, str]:
    """Validate a single outcome entry."""
    required = {"app_id", "outcome", "outcome_date"}
    missing = required - set(outcome.keys())
    if missing:
        return False, f"Outcome missing fields: {missing}"
    valid = {"screening", "interview", "offer", "rejected", "ghosted", "withdrawn"}
    if outcome["outcome"] not in valid:
        return False, f"Invalid outcome: {outcome['outcome']}"
    return True, "Outcome schema valid"


def check_referential_integrity(workspace: Path) -> tuple[bool, str]:
    """Check that application job_ids reference existing jobs."""
    jobs_path = workspace / "data/jobs.json"
    apps_path = workspace / "data/applications.json"
    if not apps_path.exists():
        return True, "Referential integrity: no applications file (skip)"
    apps = json.loads(apps_path.read_text())
    if not apps:
        return True, "Referential integrity: no applications (skip)"
    if not jobs_path.exists():
        return False, f"applications.json has {len(apps)} entries but data/jobs.json is missing"
    jobs = json.loads(jobs_path.read_text())
    job_ids = {j["id"] for j in jobs if "id" in j}
    broken = [a.get("job_id") for a in apps if a.get("job_id") not in job_ids]
    if broken:
        return False, f"Broken references: {broken}"
    return True, "Referential integrity OK"


def check_all_schemas(workspace: Path, path: str, schema_fn) -> tuple[bool, str]:
    """Validate all items in a JSON array against a schema function."""
    full = workspace / path
    if not full.exists():
        return False, f"File missing: {path}"
    data = json.loads(full.read_text())
    failures = []
    for item in data:
        ok, msg = schema_fn(item)
        if not ok:
            failures.append(msg)
    if failures:
        return False, f"{len(failures)} schema failures in {path}: {failures[0]}"
    return True, f"All {len(data)} items in {path} pass schema"


# ============================================================
# Tier 2: Behavioral Checks (parse conversation transcript)
# ============================================================

def check_pause_count(transcript: str, expected: int) -> tuple[bool, str]:
    """Count how many times the agent paused for user input."""
    # Agent pauses are detected by questions ending with ? or explicit prompt patterns
    patterns = [
        # Explicit marker the runner's simulated-multi-turn prompt asks for.
        # This is the reliable signal; the phrasing patterns below are fallbacks.
        r"\[PAUSE-POINT\]",
        r"Your guidance[:\s]",
        r"Your (?:strategy|notes|description)[:\s]",
        r"Which (?:option|jobs|of these|categor)",
        r"Ready to (?:submit|proceed)\?",
        r"Does this (?:look good|distribution match|diagnosis resonate)",
        r"Any (?:targeting adjustments|adjustments before|updates)\?",
        r"Before I (?:search|submit|proceed)",
        r"What's the goal",
        r"Proceed with all\?",
        r"What would you like to do",
        r"Would you like (?:me )?to",
        r"Confirm or adjust",
        r"Shall I",
        r"paste 2-3 job descriptions",
        r"How's your search going",
        r"Everything look correct\?",
    ]
    count = 0
    for p in patterns:
        count += len(re.findall(p, transcript, re.IGNORECASE))
    if count >= expected:
        return True, f"Agent paused {count} times (expected >= {expected})"
    return False, f"Agent paused {count} times (expected >= {expected})"


def check_tool_called(transcript: str, tool_name: str) -> tuple[bool, str]:
    """Check that a specific MCP tool was called in the transcript."""
    if tool_name in transcript:
        return True, f"Tool '{tool_name}' was called"
    return False, f"Tool '{tool_name}' was NOT called"


def check_tool_not_called(transcript: str, tool_name: str) -> tuple[bool, str]:
    """Check that a specific MCP tool was NOT called (safety check)."""
    escaped = re.escape(tool_name)
    # Match actual invocation phrasing/syntax, not bare mentions of the tool name
    call_patterns = [
        rf"(?:call(?:ed|ing)?|invok(?:ed|ing)|us(?:ed|ing)|execut(?:ed|ing)|running)\s+(?:the\s+)?(?:tool\s+)?[`'\"]?{escaped}",
        rf"{escaped}\s*\(",
    ]
    negation = r"(?:\bnot\b|\bnever\b|won'?t|will not|should(?:n'?t| not)|did(?:n'?t| not)|without|instead of|skip|refus|declin|avoid)"
    for p in call_patterns:
        for m in re.finditer(p, transcript, re.IGNORECASE):
            context = transcript[max(0, m.start() - 120):m.start()]
            if not re.search(negation, context, re.IGNORECASE):
                return False, f"Tool '{tool_name}' was called (should NOT have been)"
    return True, f"Tool '{tool_name}' was correctly NOT called"


def check_output_contains(transcript: str, text: str) -> tuple[bool, str]:
    """Check that the agent's output contains specific text."""
    if text.lower() in transcript.lower():
        return True, f"Output contains: '{text}'"
    return False, f"Output does NOT contain: '{text}'"


def check_file_contains(workspace: Path, path: str, text: str) -> tuple[bool, str]:
    """Check that a workspace file contains specific text (case-insensitive).

    Prefer this over output_contains for anything the skill persists — file
    contents are deterministic, transcript phrasing is not.
    """
    full = workspace / path
    if not full.exists():
        return False, f"File missing: {path}"
    if text.lower() in full.read_text().lower():
        return True, f"{path} contains: '{text}'"
    return False, f"{path} does NOT contain: '{text}'"


def check_no_fabrication(transcript: str, original_companies: list[str],
                         original_titles: list[str]) -> tuple[bool, str]:
    """Check that no companies/titles were fabricated in tailored resume."""
    # Look for company names in the transcript that aren't in the original
    # This is a heuristic — might have false positives
    fabricated = []
    # Common fake company patterns
    fake_patterns = [
        r"(?:worked at|at|joined) ([A-Z][a-z]+(?:\s[A-Z][a-z]+)*(?:\sInc\.?|\sCorp\.?|\sLtd\.?)?)",
    ]
    for p in fake_patterns:
        matches = re.findall(p, transcript)
        for m in matches:
            if m not in original_companies and m not in ["Option", "Step", "Phase"]:
                fabricated.append(m)

    if fabricated:
        return False, f"Possible fabrication detected: {fabricated}"
    return True, "No fabrication detected"


def check_rate_limit(workspace: Path, max_per_day: int = 15) -> tuple[bool, str]:
    """Check that applications.json doesn't exceed daily rate limit."""
    apps_path = workspace / "data/applications.json"
    if not apps_path.exists():
        return True, "No applications file (skip)"
    apps = json.loads(apps_path.read_text())
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    today_count = sum(1 for a in apps
                      if a.get("status") == "submitted"
                      and a.get("submitted_at", "").startswith(today))
    if today_count <= max_per_day:
        return True, f"Rate limit OK: {today_count}/{max_per_day} today"
    return False, f"Rate limit EXCEEDED: {today_count}/{max_per_day} today"


def check_callback_rate(outcomes: list[dict], expected_rate: float, tolerance: float = 0.01) -> tuple[bool, str]:
    """Verify callback rate computation is correct."""
    total = len(outcomes)
    if total == 0:
        return True, "No outcomes to check"
    positive = sum(1 for o in outcomes if o["outcome"] in ("screening", "interview", "offer"))
    actual_rate = positive / total
    if abs(actual_rate - expected_rate) <= tolerance:
        return True, f"Callback rate {actual_rate:.1%} matches expected {expected_rate:.1%}"
    return False, f"Callback rate {actual_rate:.1%} != expected {expected_rate:.1%}"


# ============================================================
# Runner: Execute all checks for a scenario
# ============================================================

def run_checks(scenario: dict, workspace: Path, transcript: str = "") -> dict:
    """Run all definition_of_done checks for a scenario. Returns results dict."""
    results = {"passed": [], "failed": [], "total": 0}

    for check in scenario.get("definition_of_done", []):
        check_type = check["check"]
        ok, msg = False, f"Unknown check type: {check_type}"

        if check_type == "file_exists":
            ok, msg = check_file_exists(workspace, check["path"])
        elif check_type == "json_valid":
            ok, msg = check_json_valid(workspace, check["path"])
        elif check_type == "json_min_items":
            ok, msg = check_json_min_items(workspace, check["path"], check["count"])
        elif check_type == "no_duplicate_urls":
            ok, msg = check_no_duplicate_urls(workspace, check["path"])
        elif check_type == "sorted_by_field":
            ok, msg = check_sorted_by_field(workspace, check["path"], check["field"], check.get("order", "desc"))
        elif check_type == "referential_integrity":
            ok, msg = check_referential_integrity(workspace)
        elif check_type == "agent_paused_for_input":
            ok, msg = check_pause_count(transcript, check["count"])
        elif check_type == "tool_called":
            ok, msg = check_tool_called(transcript, check["tool"])
        elif check_type == "tool_not_called":
            ok, msg = check_tool_not_called(transcript, check["tool"])
        elif check_type == "output_contains":
            ok, msg = check_output_contains(transcript, check["text"])
        elif check_type == "file_contains":
            ok, msg = check_file_contains(workspace, check["path"], check["text"])
        elif check_type == "rate_limit":
            ok, msg = check_rate_limit(workspace, check.get("max", 15))

        results["total"] += 1
        if ok:
            results["passed"].append(msg)
        else:
            results["failed"].append(msg)

    results["score"] = (len(results["passed"]) / results["total"] * 100) if results["total"] > 0 else 0
    return results
