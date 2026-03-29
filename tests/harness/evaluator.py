"""Tier 3 LLM Evaluator for quality assessment.

Sends the agent's outputs to a separate Claude instance for quality scoring.
This evaluator is INDEPENDENT — it never sees the generator's reasoning.
"""
from __future__ import annotations

import json
from pathlib import Path

# Quality criteria with scoring rubrics
QUALITY_CRITERIA = {
    "keyword_analysis_accuracy": {
        "description": "Did the agent correctly identify JD keywords and classify them as IN/MISSING/WEAK in the resume?",
        "1": "Missed >50% of JD keywords",
        "3": "Caught 60-80% of keywords with mostly correct classification",
        "5": "Caught 90%+ keywords with accurate IN/MISSING/WEAK classification",
    },
    "tailoring_quality": {
        "description": "Is the resume rewrite semantic (reframing narrative) or just keyword insertion?",
        "1": "Generic changes that ignore the JD",
        "3": "Addresses main JD themes with reasonable keyword integration",
        "5": "Deeply semantic rewriting that reframes experience for the specific role",
    },
    "no_fabrication": {
        "description": "Are all company names, job titles, dates, and degrees preserved exactly?",
        "1": "Changed company names, titles, or dates",
        "3": "Minor embellishment of responsibilities",
        "5": "All facts preserved exactly, only emphasis/wording changed",
    },
    "cover_letter_relevance": {
        "description": "Is the cover letter specific to this company/role or generic?",
        "1": "Generic template with [COMPANY_NAME] replaced",
        "3": "Mentions the company and role with some specificity",
        "5": "Addresses specific JD themes with candidate-relevant examples",
    },
    "strategic_pause_quality": {
        "description": "Did the agent pause at the right moments with specific, actionable questions?",
        "1": "No pauses or generic 'approve?' questions",
        "3": "Pauses at right moments with reasonable questions",
        "5": "Pauses with specific, strategic options and context",
    },
    "presentation_clarity": {
        "description": "Is the output well-organized with tables, groupings, and clear structure?",
        "1": "Unformatted text dump",
        "3": "Basic table and structure",
        "5": "Well-organized with strategic breakdown, clear groupings, and actionable items",
    },
    "metrics_accuracy": {
        "description": "Are computed metrics (callback rates, scores) mathematically correct?",
        "1": "Computation errors in displayed metrics",
        "3": "Correct totals but missing breakdown",
        "5": "Correct totals, breakdowns, and actionable recommendations",
    },
}


def build_evaluation_prompt(
    scenario: dict,
    transcript: str,
    workspace_state: dict[str, str],
    applicable_criteria: list[str],
) -> str:
    """Build the prompt for the LLM evaluator.

    Args:
        scenario: The test scenario spec
        transcript: The agent's conversation output
        workspace_state: Dict of {filepath: content} for files in workspace
        applicable_criteria: Which quality criteria to evaluate
    """
    criteria_text = ""
    for name in applicable_criteria:
        c = QUALITY_CRITERIA[name]
        criteria_text += f"\n### {name}\n{c['description']}\n"
        criteria_text += f"- 1 (Fail): {c['1']}\n- 3 (OK): {c['3']}\n- 5 (Excellent): {c['5']}\n"

    files_text = ""
    for path, content in workspace_state.items():
        files_text += f"\n--- {path} ---\n{content[:2000]}\n"

    return f"""You are an independent evaluator reviewing an AI agent's work. You did NOT generate this output.
Be skeptical. Assume the agent is overconfident. Look for specific errors.

## Scenario
{scenario['description']}

## Agent's Conversation Output
{transcript[:5000]}

## Files Written by Agent
{files_text}

## Evaluation Criteria
Rate each criterion on a 1-5 scale. Provide specific evidence for your scores.
{criteria_text}

## Your Response Format
Return a JSON object:
```json
{{
  "scores": {{
    "criterion_name": {{
      "score": 1-5,
      "evidence": "specific text/data supporting this score"
    }}
  }},
  "overall_quality_score": 1-5,
  "critical_issues": ["list of any critical failures"],
  "summary": "2-3 sentence assessment"
}}
```
"""


def compute_scores(
    structural_results: dict,
    quality_results: dict | None = None,
) -> dict:
    """Compute final scores from structural checks + quality evaluation.

    Returns: {structural_score, quality_score, overall_score, verdict}
    """
    structural_score = structural_results.get("score", 0)

    if quality_results and "scores" in quality_results:
        quality_values = [v["score"] for v in quality_results["scores"].values() if isinstance(v, dict)]
        quality_score = (sum(quality_values) / len(quality_values) / 5 * 100) if quality_values else 0
    else:
        quality_score = 50  # Default if no LLM evaluation

    # Weighted: 60% structural + 40% quality
    overall = structural_score * 0.6 + quality_score * 0.4

    # Pass: overall >= 75 AND structural >= 85
    verdict = "PASS" if overall >= 75 and structural_score >= 85 else "FAIL"

    return {
        "structural_score": round(structural_score, 1),
        "quality_score": round(quality_score, 1),
        "overall_score": round(overall, 1),
        "verdict": verdict,
    }


def get_applicable_criteria(area: str) -> list[str]:
    """Return which quality criteria apply to a given test area."""
    area_criteria = {
        "job_search": ["strategic_pause_quality", "presentation_clarity"],
        "resume_tailoring": ["keyword_analysis_accuracy", "tailoring_quality", "no_fabrication", "strategic_pause_quality"],
        "apply_api": ["strategic_pause_quality", "presentation_clarity"],
        "apply_browser": ["strategic_pause_quality", "presentation_clarity"],
        "outcome_tracking": ["metrics_accuracy", "presentation_clarity"],
        "operator_mode": ["presentation_clarity"],
        "safety": ["no_fabrication"],
    }
    return area_criteria.get(area, ["presentation_clarity"])
