"""Observability logging for harness runs.

Writes per-scenario logs and aggregate summary to tests/harness/logs/.
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

LOGS_DIR = Path(__file__).parent / "logs"


def log_scenario_result(
    scenario_id: str,
    round_num: int,
    duration_seconds: float,
    structural_score: float,
    quality_score: float,
    overall_score: float,
    checks_passed: int,
    checks_failed: int,
    checks_total: int,
    failed_checks: list[str],
    tool_calls: list[str] | None = None,
    verdict: str = "PENDING",
    feedback: str | None = None,
    transcript: str = "",
) -> Path:
    """Write a per-scenario log file. Returns the log file path."""
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{scenario_id}_r{round_num}.json"

    log = {
        "scenario_id": scenario_id,
        "round": round_num,
        "timestamp": datetime.utcnow().isoformat(),
        "duration_seconds": round(duration_seconds, 2),
        "scores": {
            "structural": round(structural_score, 1),
            "quality": round(quality_score, 1),
            "overall": round(overall_score, 1),
        },
        "checks": {
            "passed": checks_passed,
            "failed": checks_failed,
            "total": checks_total,
            "failures": failed_checks,
        },
        "tool_calls": tool_calls or [],
        "verdict": verdict,
        "feedback_for_next_round": feedback,
        # Truncated transcript so failures can be diagnosed after the fact
        "transcript": transcript[:30000],
    }

    path = LOGS_DIR / filename
    path.write_text(json.dumps(log, indent=2))
    return path


def update_summary(scenario_results: list[dict]) -> Path:
    """Write/update the aggregate summary.json from all scenario results."""
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    total = len(scenario_results)
    passed = sum(1 for r in scenario_results if r["verdict"] == "PASS")
    failed_scenarios = [r["scenario_id"] for r in scenario_results if r["verdict"] == "FAIL"]

    # Group by area
    by_area: dict[str, dict] = {}
    for r in scenario_results:
        area = r.get("area", "unknown")
        if area not in by_area:
            by_area[area] = {"scenarios": 0, "passed": 0, "scores": []}
        by_area[area]["scenarios"] += 1
        if r["verdict"] == "PASS":
            by_area[area]["passed"] += 1
        by_area[area]["scores"].append(r.get("overall_score", 0))

    area_summary = {}
    for area, data in by_area.items():
        avg_score = sum(data["scores"]) / len(data["scores"]) if data["scores"] else 0
        area_summary[area] = {
            "scenarios": data["scenarios"],
            "passed": data["passed"],
            "avg_score": round(avg_score, 1),
        }

    summary = {
        "run_date": datetime.utcnow().strftime("%Y-%m-%d"),
        "total_scenarios": total,
        "passed": passed,
        "failed": total - passed,
        "pass_rate": round(passed / total * 100, 1) if total > 0 else 0,
        "by_area": area_summary,
        "failed_scenarios": failed_scenarios,
    }

    path = LOGS_DIR / "summary.json"
    path.write_text(json.dumps(summary, indent=2))
    return path
