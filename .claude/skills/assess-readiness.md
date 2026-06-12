---
name: assess-readiness
description: Assess your career readiness score per target category. Usage: /assess-readiness [category]
user_invocable: true
---

# Career Readiness Assessment

Compute a per-category readiness score (0-100) showing how prepared you are for a specific type of role. Identifies gaps and generates an improvement plan.

## Step 1: Determine Mode

- **Solo mode**: Read `data/config/candidate.yaml` and resume
- **Operator mode**: Read `data/clients/{name}/candidate.yaml` and resume

If no category specified, assess ALL categories the user is targeting.

## Step 2: Identify Target Categories

1. Read the user's target titles and preferences from candidate.yaml
2. Map to the 8 standard categories:
   - A: BigTech Infrastructure IC
   - B: BigTech Engineering Leadership
   - C: Growth-Stage SaaS Infrastructure
   - D: Growth-Stage Product Leadership
   - E: Fintech / Regulated Industry
   - F: Data / ML / AI Platform
   - G: Startup / Early-Stage
   - H: VP / Executive Level

3. If user hasn't specified, suggest 2-4 categories based on their profile and ask to confirm.

## Step 3: Score Each Category (Lite or Full)

For each target category, compute 5 dimension scores:

### Lite Score (Tier 1 — AI automated)

| Dimension | Weight | How AI Computes |
|-----------|--------|----------------|
| Keyword Match | 25% | Compare resume keywords against category's top 30 keywords |
| Experience Alignment | 25% | How directly past roles match what this category wants |
| Skills Coverage | 20% | Technical + leadership skills overlap with category requirements |
| Narrative Strength | 15% | Does summary + bullet framing match category positioning? |
| Market Competitiveness | 15% | Seniority level + comp expectations vs market supply |

### Full Score (Tier 2 — Expert reviewed)

Same 5 dimensions, but expert adds:
- Written narrative assessment for each dimension
- Comparison to successful candidates in the same category (from outcome data)
- Honest assessment: "You should NOT target this category. Here's why."
- Actionable notes: "Your resume reads like a big-company manager. Needs to read like a platform builder."

## Step 4: Present Results (PAUSE)

```
Career Readiness Assessment
━━━━━━━━━━━━━━━━━━━━━━━━━━

Category C: Growth-Stage SaaS Infrastructure — Score: 64/100

| Dimension | Score | Detail |
|-----------|-------|--------|
| Keyword Match | 58 | 18/30 category keywords found. Missing: observability, platform engineering, multi-tenant |
| Experience Alignment | 72 | Recent EM role aligns well. Startup CTO experience is strong for this category. |
| Skills Coverage | 60 | Strong on Kubernetes/AWS. Missing: Terraform, CI/CD pipeline design |
| Narrative Strength | 55 | Summary reads as "big-company manager." This category wants "builder who ships." |
| Market Competitiveness | 70 | 12 years experience is strong. $250K expectation is at market. |

Score Range:
  85-100: Strong fit — apply confidently
  70-84:  Good fit with gaps — addressable with tailoring
  55-69:  Moderate fit — significant positioning work needed ← YOU ARE HERE
  Below 55: Weak fit — consider different category

TOP 3 GAPS TO FIX:
1. [HIGH] Rewrite summary from "manager" to "platform builder who ships"
2. [HIGH] Add observability + platform engineering keywords (you have the experience, just not the terms)
3. [MED] Add Terraform to skills — mention it in the infrastructure migration bullet

ESTIMATED SCORE AFTER FIXES: 78-82
```

If assessing multiple categories, show all scores in a comparison table:
```
| Category | Score | Verdict | Key Gap |
|----------|-------|---------|---------|
| C: Growth SaaS Infra | 64 | Moderate — needs positioning work | "manager" → "builder" narrative |
| B: BigTech EM | 78 | Good fit — minor keyword gaps | Add stakeholder management examples |
| G: Startup | 71 | Good fit — needs hands-on signal | Add recent coding/building examples |
```

## Step 5: Ask for Input (PAUSE)

```
Based on this assessment:
- Category B (BigTech EM) is your strongest fit at 78
- Category C (Growth SaaS) has the most upside if you fix positioning
- Category G (Startup) is viable but needs hands-on credibility

Which categories should we focus on?
Want me to generate a 10-item improvement checklist here?
Want me to start tailoring for a specific category? → /tailor-resume
```

## Step 6: Save Results

Save scores to appropriate location:
- Solo mode: `data/readiness.json`
- Operator mode: `data/clients/{name}/categories.json`

Include timestamp, scores, gaps, and any expert notes.
