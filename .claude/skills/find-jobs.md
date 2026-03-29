---
name: find-jobs
description: Search for jobs with strategic targeting. Usage: /find-jobs [optional title or location override]
user_invocable: true
---

# Find Jobs

Three phases with two strategic pause points.

## Phase A: Pre-Search Strategy (PAUSE 1)

1. Read `data/config/candidate.yaml` for default search parameters
2. Read `data/search_strategy.json` if it exists (load prior operator preferences)
3. Present current targeting to operator:
   ```
   Current search targeting:
   - Titles: [from yaml]
   - Locations: [from yaml]
   - Remote only: [from yaml]
   - Excluded companies: [from strategy or yaml]
   - Salary floor: [from yaml]
   - Sites: [from yaml]
   - Max age: [hours_old] hours
   ```
4. Ask operator for strategic input:
   ```
   Before I search, any targeting adjustments?
   Examples: "Only remote roles", "Skip Amazon and Meta", "Add 'VP Engineering' as a title",
   "Focus on Series B-D startups", "Raise salary floor to $200K", "Include contract roles"
   Your guidance (or 'go' to proceed with current settings):
   ```
5. Incorporate operator's guidance into search parameters
6. Save updated preferences to `data/search_strategy.json`

If user provided a custom title or location as argument, use that as an override.

## Phase B: Search Execution (no pause)

7. For each title, call `scrape_jobs` from jobspy MCP:
   - `scrape_jobs(site_name=sites, search_term=title, location=location, results_wanted=30, hours_old=72)`
8. Collect all results across searches
9. Deduplicate: compare title + company + location, remove near-duplicates
10. Rank by relevance: title match, location match, salary fit, skills overlap with candidate profile
11. Read `data/jobs.json`, append new jobs (skip if URL already exists), write back

## Phase C: Post-Search Strategic Review (PAUSE 2)

12. Present results grouped strategically:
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

    Top 15 by relevance:
    | # | Score | Title | Company | Location | Salary | Remote? | Source |
    ```

13. Ask operator for strategic guidance:
    ```
    Does this distribution match your strategy?
    Examples: "Drop all onsite roles", "Focus on the growth-stage companies",
    "Show me only remote with score 70+", "Re-weight to prioritize startups",
    "This person should actually target IC roles, not management — re-search"
    Your guidance:
    ```

14. Apply operator's filtering/re-ranking if provided
15. Present final shortlist
16. Ask: "Which of these should I prepare applications for? (e.g., 'top 5', '1,3,7', or 'all above 75')"
