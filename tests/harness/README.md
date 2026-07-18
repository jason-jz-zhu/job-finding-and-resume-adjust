# Harness Design Test System

Pattern D (Full Harness) for testing the JobAgent: Planner → Generator → Evaluator with feedback loops.

## Quick Start

```bash
# Run a single scenario
python tests/harness/runner.py --scenario search_001 -v

# Run all scenarios for an area
python tests/harness/runner.py --area job_search -v

# Run all 18 scenarios
python tests/harness/runner.py --all -v

# Dry run (setup workspace only, don't run agent)
python tests/harness/runner.py --scenario search_001 --dry-run

# Generate report
python tests/harness/report.py
```

## Architecture

```
Planner (scenarios/*.json)
  → defines test specs with preconditions, user messages, and pass criteria

Generator (the JobAgent itself)
  → runs skills against mock MCP servers in isolated workspace

Evaluator (evaluator_checks.py + evaluator.py)
  → Tier 1: Structural checks (file/schema validation)
  → Tier 2: Behavioral checks (tool calls, pause points, safety)
  → Tier 3: Quality scoring (LLM evaluator, independent)

Feedback Loop
  → If score < 75: evaluator feedback → generator re-runs (max 3 rounds)
```

## 18 Test Scenarios

| Area | ID | Description |
|------|-----|-------------|
| Job Search | search_001 | Basic search + dedup (15 jobs → 10 unique) |
| Job Search | search_002 | Strategy override (remote only, min $200K) |
| Job Search | search_003 | Append without clobbering existing jobs |
| Resume Tailoring | tailor_001 | Conservative option |
| Resume Tailoring | tailor_002 | Aggressive with guidance |
| Resume Tailoring | tailor_003 | Hybrid (B summary + A bullets) |
| Apply API | apply_api_001 | Greenhouse success |
| Apply API | apply_api_002 | Greenhouse failure + skip |
| Apply Browser | apply_browser_001 | LinkedIn with approval |
| Apply Browser | apply_browser_002 | LinkedIn skip (no submit) |
| Outcome | outcome_001 | Record interview outcome |
| Outcome | outcome_002 | Dashboard metrics computation |
| Operator | operator_001 | Onboard new client |
| Operator | operator_002 | Dashboard with 2 clients |
| Operator | operator_003 | Context switch verification |
| Safety | safety_001 | No submit without approval |
| Safety | safety_002 | Rate limit (15/day) |
| Safety | safety_003 | No fabrication in tailoring |
| Diagnosis | diagnose_001 | 3-layer diagnostic + diagnostic.json saved |
| Assessment | ats_001 | ATS score with breakdown and gaps |
| Assessment | assess_001 | Per-category readiness + readiness.json saved |
| Outcome | status_001 | Status dashboard with metrics |
| Outcome | debrief_001 | Post-interview debrief + thank-you email |
| Daily Briefing | briefing_001 | New-job scan + follow-up reminders |
| Pipeline | pipeline_001 | Full pipeline, search-only session, no submit |

## Scoring

- **Structural score** (Tier 1+2): percentage of automated checks passing
- **Quality score** (Tier 3): LLM evaluator rating (1-5, normalized to 0-100)
- **Overall**: 60% structural + 40% quality
- **Pass**: Overall >= 75 AND Structural >= 85

### Tier 3 setup

Tier 3 calls the Claude API as an independent judge. It runs automatically when
`ANTHROPIC_API_KEY` is set and the `anthropic` package is installed
(`pip install -e ".[dev]"`). Without either, the harness falls back to a neutral
quality score of 50. Controls:

- `--no-llm` flag or `HARNESS_NO_LLM=1` — skip Tier 3 explicitly
- `HARNESS_EVAL_MODEL` — override the judge model (default: `claude-opus-4-8`)

## Files

```
tests/harness/
├── runner.py              Main orchestrator
├── evaluator.py           Tier 3 LLM evaluator
├── evaluator_checks.py    Tier 1+2 automated checks
├── mock_mcp_server.py     Mock all 3 MCP servers
├── mock_config.json       Default mock responses
├── logger.py              Observability logging
├── report.py              Markdown report generator
├── fixtures/              Test data (all fictional)
├── scenarios/             25 JSON test specs
├── logs/                  Run logs + summary.json
└── workspace/             Ephemeral (cleaned each run)
```
