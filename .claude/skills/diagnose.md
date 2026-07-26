---
name: diagnose
description: Career diagnostic — find out WHY you're not getting interviews and get a fix plan. Usage: /diagnose
user_invocable: true
---

# Career Diagnostic

The core product. Not "improve your resume" — "find out what's actually wrong and fix it."

This is the FIRST thing every new user should run. Everything else follows from the diagnosis.

## Step 1: Collect Inputs

1. Read resume (from candidate.yaml path, or user uploads/pastes)
2. Ask: "What roles are you targeting? Paste 2-3 job descriptions you're interested in, or describe the type of role."
3. Ask: "How's your search going so far? How many applications, how many callbacks?"
4. Read outcome evidence if it exists — this turns the diagnosis from self-reported estimates into measured data:
   - `data/metrics/outcomes.json` — outcome records with strategy, ATS score, platform
   - `data/applications_archive/*/outcome.md` — per-application archives (written by `/update-outcome`)
   - `data/jobs.json` — to map each application's job back to its category
   Only applications with a **final** status (offer, rejected, ghosted, withdrawn) count as calibration evidence; in-progress ones are noted but not counted.

## Step 2: Run Diagnostic

Analyze THREE layers (only ~2-3% of applications convert to an interview — each layer is a place the rest die):

### Layer 1: ATS & Screening (machine reads your application)
- Run ATS keyword analysis against each target JD
- Score: keyword match %, skills coverage, formatting
- Identify: which keywords are missing, which are present but buried
- Framing matters: keywords drive **ranking and recruiter-search visibility**, not auto-rejection (that's a debunked myth). The machine-side risks that DO instantly kill applications are **knockout questions** (work auth, years, location — wrong answer = unreviewed rejection; check the user's answers match the JD's hard requirements) and, increasingly, **AI pre-screening** against the JD's stated criteria.

### Layer 2: Recruiter Scan (Human spends 11 seconds)
- Evaluate: Is your impact visible in the first 1/3 of the resume?
- Check: Are achievements quantified? Can a recruiter see "this person delivered results" in 11 seconds?
- Check: Does the summary tell a clear story or is it generic?

### Layer 3: Positioning (Hiring manager decides "is this my person?")
- Analyze: What story does your resume tell?
- Compare: What story does the TARGET role need to hear?
- Identify the GAP between these two stories
- Map to categories: which categories is this resume strong for? Weak for?

### Layer 0: Outcome Calibration (only when outcome evidence exists)

If Step 1 found resolved applications, compute what the market actually said — this evidence outranks any estimate the three layers above produce:

- **Per category**: callbacks / applications for each category the user applied in
- **Per resume strategy**: conservative vs moderate vs aggressive callback rates
- **Per platform**: response rates by submission channel
- **ATS score vs outcome**: did higher-scored resumes actually get more callbacks?

Rules:
- Minimum 3 resolved applications before drawing any conclusion; below that, note "insufficient data" and skip
- Flag but don't over-fit small samples (2 rejections in a category is a signal to watch, not proof)
- Where calibration contradicts a layer score, say so explicitly: "Your bigtech_em resume scores 78 on paper, but 0/6 callbacks says the market disagrees — trust the market."

## Step 3: Identify Core Problem (PAUSE)

Present the diagnosis to user. Be honest and specific:

```
Career Diagnostic Report
━━━━━━━━━━━━━━━━━━━━━━━

YOUR CORE PROBLEM: [one sentence — the real issue]

Examples of core problems (pick the one that fits):
- "Your resume tells the wrong story for the roles you're targeting"
- "Your resume passes ATS but fails the 11-second recruiter scan — no visible impact"
- "You're targeting roles in 3 different categories with one generic resume"
- "Your keywords are fine but your experience level doesn't match target roles"
- "Your resume is strong but you're applying to the wrong companies"
```

Then show specific findings:

```
LAYER 1: ATS Filter
  Score: [X]/100
  Status: [Passing / Failing / Borderline]
  Missing keywords: [list]
  Fix effort: [Low — just add keywords]

LAYER 2: Recruiter Scan
  First impression: "[what a recruiter thinks in 11 seconds]"
  Quantified achievements: [X of Y bullets have numbers]
  Summary clarity: [Clear / Vague / Generic / Missing]
  Fix effort: [Medium — rewrite summary + top bullets]

LAYER 3: Positioning
  Your resume says: "[the story your resume currently tells]"
  Target roles need: "[the story they want to hear]"
  Gap: [description of the mismatch]

  Category fit:
  | Category | Score | Verdict |
  | Growth SaaS Infra | 52 | Moderate — your resume reads as "big company" |
  | BigTech EM | 78 | Good fit — minor keyword gaps |
  | Startup | 45 | Weak — no "hands-on builder" signal |

  Fix effort: [High — requires narrative repositioning, not just keywords]
```

Bottom line:
```
IF YOU FIX THESE ISSUES:
  Estimated score improvement: [X] → [Y]
  Estimated callback rate: ~[current]% → ~[projected]%

  Priority fixes (in order):
  1. [Most impactful fix] — impact: [high/medium]
  2. [Second fix]
  3. [Third fix]
```

## Step 4: Get User Reaction (PAUSE)

```
Does this diagnosis resonate? Does it match your experience?

If you've been getting callbacks from [Category A] but not [Category B],
that confirms the positioning gap I identified.

What would you like to do?
- Fix the issues yourself (I'll give you the specific changes to make)
- Have me fix them → /tailor-resume with diagnostic context
- Get expert deep-dive → Tier 2 Career Readiness (expert validates diagnosis + guides fixes)
```

## Step 5: Generate Fix Plan

Based on the diagnosis, generate a prioritized fix list:

```
Your Fix Plan (3 items, ~2-4 hours of work)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Fix 1: [CRITICAL] Rewrite your professional summary
  Current: "Experienced engineering manager with 12 years..."
  Should be: "Platform engineering leader who built [specific thing]
  serving [scale]. Track record of [key outcome] at [companies]."
  Why: This is the first thing recruiters read. Currently it's generic.
  Time: 30 min

Fix 2: [HIGH] Add missing keywords to 4 bullets
  Bullet 3 at Company X: add "observability" (you did monitoring — same thing, different word)
  Bullet 1 at Company Y: add "cost optimization" (you reduced infra spend — reframe it)
  Time: 20 min

Fix 3: [HIGH] Create separate resume for [Category B]
  Your current resume targets [Category A] well.
  For [Category B], you need to lead with [different narrative].
  Time: 1-2 hours (or use /tailor-resume)

After fixes:
  Run /ats-score to verify improvement
  Run /diagnose again to confirm issues are resolved
```

## Step 6: Save Diagnostic

Save to `data/diagnostic.json` (or `data/clients/{name}/diagnostic.json`). This is the canonical schema (also documented in CLAUDE.md — keep both in sync):
```json
{
  "diagnosed_at": "ISO timestamp",
  "core_problem": "positioning mismatch — resume tells big-company story, targeting startups",
  "layers": {
    "ats": {"score": 62, "status": "borderline", "missing_keywords": ["observability", "cost optimization"]},
    "recruiter_scan": {"score": 45, "quantified_bullets": 3, "total_bullets": 12},
    "positioning": {"resume_story": "big company infrastructure manager", "target_needs": "platform builder", "gap": "high"}
  },
  "category_scores": {"growth_saas": 52, "bigtech_em": 78, "startup": 45},
  "fixes_prescribed": [
    {"id": 1, "priority": "critical", "description": "Rewrite summary", "status": "pending"},
    {"id": 2, "priority": "high", "description": "Add keywords", "status": "pending"}
  ],
  "pre_diagnosis": {"applications": 50, "callbacks": 2, "callback_rate": 0.04},
  "post_diagnosis": {"applications": 0, "callbacks": 0, "callback_rate": null},
  "calibration": {
    "computed_at": "ISO timestamp",
    "sample_size": 9,
    "category_callback_rates": {"growth_saas": {"applications": 5, "callbacks": 2, "rate": 0.4}, "bigtech_em": {"applications": 6, "callbacks": 0, "rate": 0.0}},
    "strategy_callback_rates": {"aggressive": {"applications": 4, "callbacks": 2, "rate": 0.5}, "conservative": {"applications": 5, "callbacks": 0, "rate": 0.0}},
    "platform_response_rates": {"greenhouse": 0.4, "linkedin": 0.1},
    "adjustments": [
      {"target": "category:bigtech_em", "action": "downweight", "factor": 0.7, "reason": "0/6 callbacks despite 78 paper score"},
      {"target": "strategy:default", "action": "set", "value": "aggressive", "reason": "aggressive 2/4 vs conservative 0/5"}
    ]
  }
}
```

Field notes:
- `pre_diagnosis` comes from the user's answer in Step 1 ("how many applications, how many callbacks?")
- `post_diagnosis` starts empty — `/update-outcome` fills it in as new applications get responses
- `fixes_prescribed[].status` is updated by `/tailor-resume` (when a fix is applied) and `/update-outcome` (when validated)
- `calibration` is written by this skill only (Layer 0), and only when ≥3 resolved applications exist — omit the field entirely below that threshold. `/find-jobs` reads `calibration.adjustments` to re-weight opportunity scores; `/tailor-resume` reads `strategy:default` adjustments to pick its default strategy. Each adjustment carries its evidence in `reason` so consumers can display why a score was changed.

This data feeds into the outcome tracking system. When the user applies and gets callbacks (or doesn't), we can validate: "Did the diagnosis + fixes actually improve results?"

## Why This is the Core Product

This skill is not a feature. It's the entry point to the entire system:

```
/diagnose (know your problem)
  → /tailor-resume (fix the problem)
    → /apply (prepare/submit with the fix)
      → /update-outcome (did the fix work?)
        → /diagnose again (iterate based on data)
```

Without diagnosis, everything else is guessing. With diagnosis, everything else is targeted treatment.
