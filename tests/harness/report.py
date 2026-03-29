"""Generate a human-readable markdown report from harness logs.

Usage: python tests/harness/report.py
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

LOGS_DIR = Path(__file__).parent / "logs"
REPORT_PATH = LOGS_DIR / "report.md"


def generate_report() -> str:
    """Read summary.json and per-scenario logs, produce markdown report."""
    summary_path = LOGS_DIR / "summary.json"
    if not summary_path.exists():
        return "# Harness Report\n\nNo results yet. Run `python tests/harness/runner.py --all` first."

    summary = json.loads(summary_path.read_text())

    lines = []
    lines.append(f"# Harness Report — {summary['run_date']}")
    lines.append("")
    lines.append(f"**Pass rate: {summary['passed']}/{summary['total_scenarios']} ({summary['pass_rate']}%)**")
    lines.append("")

    # Area breakdown
    lines.append("## Results by Area")
    lines.append("")
    lines.append("| Area | Scenarios | Passed | Avg Score |")
    lines.append("|------|-----------|--------|-----------|")
    for area, data in summary.get("by_area", {}).items():
        lines.append(f"| {area} | {data['scenarios']} | {data['passed']} | {data['avg_score']} |")
    lines.append("")

    # Failed scenarios
    if summary.get("failed_scenarios"):
        lines.append("## Failed Scenarios")
        lines.append("")
        for sid in summary["failed_scenarios"]:
            lines.append(f"- **{sid}**")
            # Find the latest log for this scenario
            logs = sorted(LOGS_DIR.glob(f"*_{sid}_*.json"), reverse=True)
            if logs:
                log = json.loads(logs[0].read_text())
                lines.append(f"  - Score: {log['scores']['overall']}")
                lines.append(f"  - Structural: {log['scores']['structural']}")
                if log.get("checks", {}).get("failures"):
                    for fail in log["checks"]["failures"][:3]:
                        lines.append(f"  - Failure: {fail}")
        lines.append("")

    # Per-scenario details
    lines.append("## All Scenarios")
    lines.append("")
    lines.append("| Scenario | Area | Score | Structural | Quality | Verdict | Rounds |")
    lines.append("|----------|------|-------|------------|---------|---------|--------|")

    for log_file in sorted(LOGS_DIR.glob("*_r*.json")):
        if log_file.name == "summary.json":
            continue
        try:
            log = json.loads(log_file.read_text())
            lines.append(
                f"| {log['scenario_id']} | {log.get('area', '?')} "
                f"| {log['scores']['overall']} | {log['scores']['structural']} "
                f"| {log['scores']['quality']} | {log['verdict']} | {log['round']} |"
            )
        except (json.JSONDecodeError, KeyError):
            continue

    lines.append("")
    lines.append(f"*Generated {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}*")

    return "\n".join(lines)


def main():
    report = generate_report()
    REPORT_PATH.write_text(report)
    print(report)
    print(f"\nReport saved to: {REPORT_PATH}")


if __name__ == "__main__":
    main()
