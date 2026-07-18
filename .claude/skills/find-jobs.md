---
name: find-jobs
description: Search for jobs and rank by opportunity quality, including role fit, hiring signals, and warm intro paths. Usage: /find-jobs [optional title or location override]
user_invocable: true
---

# Find Jobs

Opportunity search, not just job search. The goal is to find roles where the user has the highest chance of getting seen: strong role fit, active hiring signal, likely hiring manager, and warm referral path.

Default mode is **Opportunity Search**. Do not log into LinkedIn or scrape LinkedIn profiles/posts as part of this skill. Use job board results, local network exports, existing contact data, and low-risk public search snippets only.

## Search Depths

| Depth | Use When | What It Does |
|-------|----------|--------------|
| Fast Search | User wants speed or broad market scan | Jobs only: scrape, dedup, role-fit rank |
| Opportunity Search (default) | Normal `/find-jobs` run | Jobs + local warm intro matching + hiring signals |
| Deep Search | User wants top opportunities only | Opportunity Search + likely hiring manager discovery for top jobs when contact data/API is available |

Ask for depth during pre-search if unclear. Default to Opportunity Search.

## Phase A: Pre-Search Strategy (PAUSE 1)

1. Read `data/config/candidate.yaml` for default search parameters
2. Read `data/search_strategy.json` if it exists (load prior operator preferences)
2b. Read `data/diagnostic.json` if it exists and note `calibration.adjustments` — outcome-based re-weighting written by `/diagnose`. If calibration exists, mention it in the targeting summary (e.g. "Calibration active: bigtech_em downweighted ×0.7 — 0/6 callbacks").
3. Check optional network/contact data:
   - `data/network/linkedin_connections.csv` — user-exported 1st-degree LinkedIn connections
   - `data/contacts.json` — known contacts, likely hiring managers, recruiter contacts, Apollo/PDL exports
   - `data/hiring_signals.json` — previously found hiring posts, company signals, or manual notes
4. Present current targeting to operator:
   ```
   Current search targeting:
   - Titles: [from yaml]
   - Locations: [from yaml]
   - Remote only: [from yaml]
   - Excluded companies: [from strategy or yaml]
   - Salary floor: [from yaml]
   - Sites: [from yaml]
   - Max age: [hours_old] hours
   - Search depth: [Fast / Opportunity / Deep]
   - Network data: [found/not found linkedin_connections.csv]
   - Contact data: [found/not found contacts.json]
   ```
5. Ask operator for strategic input:
   ```
   Before I search, any targeting adjustments?
   Examples: "Only remote roles", "Skip Amazon and Meta", "Add 'VP Engineering' as a title",
   "Focus on Series B-D startups", "Raise salary floor to $200K", "Include contract roles",
   "Deep search top 10", "Fast search only", "Prioritize warm intros"
   Your guidance (or 'go' to proceed with current settings):
   ```
6. Incorporate operator's guidance into search parameters and depth
7. Save updated preferences to `data/search_strategy.json`

If user provided a custom title or location as argument, use that as an override.

## Phase B: Search Execution (no pause)

8. For each title, call `scrape_jobs` from jobspy MCP:
   - `scrape_jobs(site_name=sites, search_term=title, location=location, results_wanted=30, hours_old=72)`
9. Collect all results across searches
10. Deduplicate: compare title + company + location, remove near-duplicates
11. Compute role fit score (0-100):
   - Title match to target roles
   - Location/remote match
   - Salary fit if available
   - Skills overlap with candidate profile
   - Category fit from `data/config/categories.yaml` if available

### Scoring Discipline

- **Never score an unfetched posting.** If a job's `description` is empty or truncated, do not compute relevance from the title alone — set `"status": "needs_fetch"`, try fetching the job URL to fill the description, and only score once real JD text exists. A job that can't be fetched is listed separately as unscoreable, not guessed at.
- **Hard constraints veto, they don't discount.** A job that fails a deal-breaker (location the candidate won't accept, no visa sponsorship when required, salary below the hard floor) is **excluded from the ranked table** and listed separately with the reason — a 90-point job that requires relocation ranking first is a failure of the ranking, not a strong result. Soft concerns (heavy travel, ambiguous remote policy) stay in the ranking with a visible ⚠ flag.
- **These are triage scores.** Label the table as scored from JD text + profile only. The pre-apply briefing in `/apply` re-evaluates the chosen jobs in depth (company research, current news) — triage never substitutes for it.

## Phase C: Opportunity Enrichment (no pause unless data/API missing and user requested Deep Search)

12. For Opportunity Search and Deep Search, enrich each job with opportunity signals.

### Warm Intro Matching

Use only data the user provided or exported. Do not scrape LinkedIn.

1. If `data/network/linkedin_connections.csv` exists:
   - Normalize company names (casefold, strip suffixes like Inc/LLC/Corp where safe)
   - Match connections whose current company equals or closely matches the job company
   - Prefer stronger referral paths:
     - Same company and relevant engineering/product/data title
     - Senior enough to know the hiring team
     - Same function/category as the target role
     - Recent or strong relationship if notes exist in `data/contacts.json`
   - Store top 1-3 paths in `warm_intro_paths`
2. If no network export exists:
   - Set `warm_intro_score` to 0
   - Add setup hint: "Export LinkedIn 1st-degree connections to enable warm-intro ranking."

### Hiring Signal Detection

Use low-risk sources only:

- Job freshness from scrape results (`found_at`, posted age, applicant count if present)
- Repost detection from prior `data/jobs.json`
- Company job volume changes from prior runs
- Existing `data/hiring_signals.json`
- Public search snippets if the user explicitly asks for hiring-post discovery and a web/search API is available

For LinkedIn hiring posts, do not log in, do not browse profiles, and do not automate LinkedIn search. If using public search, save only:

```json
{
  "source": "public_search",
  "url": "https://linkedin.com/posts/...",
  "snippet": "I'm hiring...",
  "found_at": "ISO timestamp",
  "confidence": "low|medium|high"
}
```

### Likely Hiring Manager Discovery

Deep Search only, and only for the final/top jobs unless the operator requests otherwise.

Use `data/contacts.json` if present, or an approved third-party contact provider/API if already configured by the user. Do not infer a specific person as hiring manager from weak evidence.

Target title patterns:
- Engineering Manager
- Senior Engineering Manager
- Director of Engineering
- Senior Director Engineering
- VP Engineering
- Head of Engineering
- Head of Platform
- Head of Infrastructure
- Head of Data Engineering

Score each candidate:
- High confidence: title/team strongly matches the JD and company
- Medium confidence: engineering leader at the company in the right function
- Low confidence: recruiter, broad people leader, or company leader with weak team match

### Opportunity Score

Compute:

```text
opportunity_score =
  role_fit_score        40%
  company_fit_score     15%
  hiring_signal_score   15%
  warm_intro_score      20%
  hm_confidence_score   10%
```

If a component is unavailable, keep the score transparent. Do not silently treat unknown as positive.

### Calibration Re-weighting

If `data/diagnostic.json` has a `calibration` block (written by `/diagnose` from real outcomes), apply its `adjustments` after computing the base opportunity score:

- `category:X` with `action: downweight` and `factor: F` → multiply the opportunity score of jobs in category X by F
- `category:X` with `action: upweight` → same, factor > 1, cap the result at 100

Make every adjustment visible, never silent: adjusted jobs show both scores and the evidence, e.g. `Opp 64 (base 91, bigtech_em ×0.7 — 0/6 callbacks)`. The operator can say "ignore calibration" to rank on base scores. If there is no calibration block, skip this step — never infer adjustments from raw outcomes here; that analysis belongs to `/diagnose`.

13. Add enrichment fields to each job before saving:

```json
{
  "relevance_score": 82,
  "opportunity_score": 91,
  "role_fit_score": 84,
  "company_fit_score": 80,
  "hiring_signal_score": 75,
  "warm_intro_score": 100,
  "hm_confidence_score": 70,
  "warm_intro_paths": [
    {
      "name": "Alice Zhang",
      "company": "Acme",
      "title": "Staff Engineer",
      "relationship": "1st-degree LinkedIn connection",
      "ask": "Ask for a referral or pointer to the hiring manager"
    }
  ],
  "likely_hiring_managers": [
    {
      "name": "Bob Chen",
      "title": "VP Engineering, Platform",
      "source": "contacts.json",
      "confidence": "medium"
    }
  ],
  "hiring_signals": [
    {
      "type": "fresh_posting",
      "description": "Posted within 72 hours",
      "confidence": "medium"
    }
  ],
  "recommended_action": "Ask Alice for a warm intro before applying"
}
```

14. Read `data/jobs.json`, append new jobs (skip if URL already exists), update existing jobs with new enrichment if URL matches, write back

## Phase D: Post-Search Strategic Review (PAUSE 2)

15. Present results grouped strategically:
    ```
    Found [N] jobs. Strategic breakdown:

    By company type (estimated):
    - Big tech (FAANG+): X jobs
    - Growth stage: X jobs
    - Mid-market: X jobs
    - Startups: X jobs

    By work model:
    - Remote: X | Hybrid: X | Onsite: X

    By match quality:
    - Strong match (80+): X jobs
    - Good match (60-79): X jobs
    - Reach (40-59): X jobs

    By opportunity leverage:
    - Warm intro available: X jobs
    - Likely hiring manager found: X jobs
    - Strong hiring signal: X jobs

    Top 15 opportunities:
    | # | Opp | Fit | Title | Company | Warm Path | HM | Action |
    | 1 | 91 | 84 | EM Platform | Acme | Alice Zhang | VP Eng | Ask Alice before applying |
    ```

16. Ask operator for strategic guidance:
    ```
    Does this distribution match your strategy?
    Examples: "Drop all onsite roles", "Focus on the growth-stage companies",
    "Show me only remote with score 70+", "Re-weight to prioritize startups",
    "This person should actually target IC roles, not management — re-search",
    "Only show jobs with warm intros", "Deep search hiring managers for top 5"
    Your guidance:
    ```

17. Apply operator's filtering/re-ranking if provided
18. Present final shortlist
19. Ask: "Which of these should I prepare applications for? (e.g., 'top 5', '1,3,7', 'all above 75', or 'only jobs with warm intros')"

## Outreach Drafts

When a warm intro path exists, generate a short referral ask for the connector. Keep it manual and relationship-first:

```text
Hi [Name] — I saw [Company] is hiring for [Role]. It looks closely aligned with my [specific background]. Would you be comfortable pointing me to the right hiring manager or referring me if you think there is a fit? I can send a short blurb and resume.
```

When a likely hiring manager exists but no warm intro exists, generate a concise manual note. Do not automate sending.

## Safety Rules

- Do not use Playwright to log into LinkedIn for post search, people search, profile viewing, or messaging from this skill.
- Do not scrape LinkedIn profiles or posts directly.
- Do not create fake accounts or recommend throwaway accounts.
- Do not store private contact details unless the user provided them or an approved data provider returned them under its terms.
- Always label uncertain hiring-manager matches as uncertain.
