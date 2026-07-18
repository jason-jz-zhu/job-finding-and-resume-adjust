---
name: onboard-client
description: Structured intake for a new job seeker. Usage: /onboard-client
user_invocable: true
---

# Client Onboarding

Structured intake to set up a new job seeker's profile and strategy.

## Step 1: Basic Info

1. Ask operator to provide (or read from existing candidate.yaml):
   - Full name
   - Email address
   - Phone number
   - Current location
   - LinkedIn URL
   - GitHub URL (if technical)
   - Personal website/portfolio
   - Product tier purchased (operator mode): `position_finder` (Tier 1) or `career_readiness` (Tier 2) — see `docs/product-tiers.md` for what each includes

## Step 2: Career Context (PAUSE)

2. Ask operator about the candidate's situation:
   ```
   Tell me about this person's career situation and goals.
   Examples:
   - "Senior EM with 13 years experience, wants to stay in management at a bigger company"
   - "IC engineer who wants to transition to management, open to mid-size companies"
   - "Recently laid off from FAANG, needs to move fast, open to contract work"
   - "Career changer from finance to tech PM, has MBA and 5 years analytics experience"
   Your description:
   ```

## Step 3: Target Roles

3. Based on career context, suggest target titles:
   ```
   Based on your description, suggested target titles:
   1. [Title A]
   2. [Title B]
   3. [Title C]

   Confirm or adjust these titles?
   ```
4. Confirm locations and remote preference
5. Confirm salary expectations
6. Confirm company preferences (stage, industry, culture, excluded companies)

## Step 4: Resume Review (PAUSE)

7. Read the resume file (DOCX/PDF from the path operator provides)
8. Present structured summary:
   ```
   Resume Summary:
   - Current role: [title] at [company] ([years])
   - Total experience: [X] years
   - Key skills: [top 10]
   - Education: [degree, school]
   - Career trajectory: [2-3 sentence narrative]

   Strengths (relative to target roles):
   - [strength 1]
   - [strength 2]

   Gaps (may need to address in tailoring):
   - [gap 1]
   - [gap 2]
   ```
9. Ask operator:
   ```
   Any specific strengths to ALWAYS emphasize across all applications?
   Any weaknesses to work around or de-emphasize?
   Any career narrative framing? (e.g., "position as a builder, not a maintainer")
   Your notes:
   ```

## Step 4.5: Competency Mining (optional but recommended)

Resumes chronically undersell. Scan the candidate's public footprint and documents to surface competencies they didn't write down. Additive only — this never modifies anything already collected, and nothing is saved without confirmation.

1. **Sources** (skip any that don't exist, note what was skipped):
   - GitHub profile from Step 1: fetch pinned + recent repos; note languages, frameworks, topics from each README
   - Portfolio/personal site: tools, methods, projects mentioned
   - Certifications and courses the operator mentions: look up the official syllabus/exam guide to extract what they actually cover
   - Any extra documents provided (old resumes, LinkedIn export, reference letters): responsibilities, tools, competency language
2. **Two-pass extraction, always both**:
   - **Direct lookup**: for named tools/courses/certs, search for what skills they officially cover
   - **Inference**: for each item regardless, reason about what competencies this work implies (problem domain, standard toolchain, methods required)
3. **Present the grouped map for confirmation** before writing anything — each competency with its source (*GitHub — repo-name*, *Coursera — course title*, *reference letter — name*). Anything inferred from indirect signals is labeled as inferred.
4. On confirmation, append to candidate.yaml's skills section **with source annotations kept** — the annotations make future re-runs idempotent (already-mined items are recognized and skipped).

This matters most in operator mode: intake goes from "what the client remembered to write down" to "what the evidence shows" — and richer profiles directly improve `/find-jobs` fit scoring and `/tailor-resume`'s "missing (have it)" recovery.

## Step 5: Strategy Setting

10. Set defaults based on everything discussed:
    - Tailoring strategy: conservative / moderate / aggressive
    - Preferred platforms: [greenhouse, lever, linkedin, etc.]
    - Application pace: N applications per week
    - Cover letter default: always / only for top picks / never
    - Work authorization: [status]
    - Visa sponsorship: yes/no
    - Education level: [highest]
    - Years of experience: [N]

## Step 6: Save Profile

11. Write everything to `data/config/candidate.yaml`
12. Initialize `data/search_strategy.json` with operator's strategy notes
13. Initialize empty `data/jobs.json`, `data/applications.json`, `data/resumes.json` if not exists
14. Add base resume entry to `data/resumes.json`
15. (Operator mode) Set up tier files in the client folder:
    - Copy `data/templates/tier1-client/` (position_finder) or `data/templates/tier2-client/` (career_readiness) → `data/clients/{name}/tier.json` + `categories.json`
    - Fill in: `client_id`, `purchased_at`, `product`, `price_paid`
    - Tier 2 only: set `program_start` (today), `program_end` (+8 weeks), `guarantee.start_date` and `guarantee.deadline` (+60 days)

## Step 7: Verification (PAUSE)

16. Show complete profile summary:
    ```
    Client Profile Complete:
    - Name: [name]
    - Tier: [Position Finder / Career Readiness] (operator mode)
    - Target: [titles] in [locations]
    - Strategy: [aggressive/moderate/conservative]
    - Salary: $[X]K
    - Resume: [filename] — [X] years, [Y] key skills
    - Operator notes: "[strategy notes]"
    ```
17. Ask: "Everything look correct? Ready to start searching with /find-jobs?"
