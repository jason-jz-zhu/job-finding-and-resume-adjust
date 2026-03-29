---
name: full-pipeline
description: Run the full search → tailor → approve → apply pipeline with strategy session. Usage: /full-pipeline
user_invocable: true
---

# Full Job Application Pipeline

Six phases with strategic checkpoints throughout.

## Phase 0: Strategy Session (PAUSE)

1. Read `data/config/candidate.yaml` — summarize candidate profile
2. Read `data/search_strategy.json` — load prior preferences if any
3. Read `data/metrics/outcomes.json` — check prior results if any
4. Present to operator:
   ```
   Candidate: [name], [years] years experience, targeting [roles]

   Prior results (if any):
   - Total applications: X
   - Callback rate: Y%
   - Best strategy: [conservative/aggressive]
   - Best platform: [greenhouse/linkedin/etc]

   Current search config:
   - Titles: [list]
   - Locations: [list]
   - Sites: [list]
   ```

5. Ask operator for session strategy:
   ```
   What's the goal for this session?
   Examples:
   - "Find 20 remote infrastructure roles and apply to top 10"
   - "Focus on Series B-D startups in fintech"
   - "We need to change strategy — previous batch got low callbacks, try emphasizing leadership"
   - "Just search today, don't apply yet"
   - "Apply to these 5 specific jobs I found: [URLs]"
   Your strategy:
   ```

6. Save strategy to `data/search_strategy.json` with timestamp

## Phase 1: Search

7. Delegate to `/find-jobs` skill (includes its 2 pause points: pre-search targeting + post-search review)
8. Operator selects which jobs to pursue

## Phase 2: Tailor

9. For each selected job, delegate to `/tailor-resume` skill:
   - Show JD keyword analysis (PAUSE for guidance)
   - Generate Option A/B (PAUSE for choice)
   - Generate DOCX
   - Record in resumes.json

## Phase 2.5: Pre-Apply Checkpoint (PAUSE)

10. Show aggregated summary before applying:
    ```
    Ready to apply. Summary:

    | # | Company | Title | Resume Strategy | ATS Score | Method |
    |---|---------|-------|----------------|-----------|--------|
    | 1 | Google  | SRE   | Aggressive     | 88        | Greenhouse API |
    | 2 | Stripe  | Staff | Conservative   | 76        | Lever API |
    | 3 | Airbnb  | EM    | Aggressive     | 82        | LinkedIn Browser |
    ...

    Cover letters: X prepared, Y not prepared
    Estimated time: ~[N] minutes ([M] API + [K] browser)
    ```

11. Ask operator:
    ```
    Proceed with all [N]? Or adjust?
    Examples: "Go ahead with all", "Skip Airbnb — I want to reach out to their recruiter first",
    "Write cover letters for the API ones too", "Only do the API submissions today, save browser for tomorrow"
    Your guidance:
    ```

## Phase 3: Apply

12. For each approved application, delegate to `/apply` skill:
    - Show pre-apply briefing (PAUSE for guidance)
    - Submit via API or browser
    - Show confirmation
    - Update applications.json
    - Wait 3 minutes between browser submissions

## Phase 4: Report

13. Show session summary:
    ```
    Session Complete

    Searched: [N] titles across [M] sites
    Found: [X] new jobs
    Tailored: [Y] resumes
    Applied: [Z] ([A] API + [B] browser + [C] skipped)

    Applications:
    | Company | Title | Method | Status | ATS Score | Cover Letter |

    Time spent: ~[N] minutes
    ```

## Phase 5: Post-Apply Check-in (PAUSE)

14. Present next steps:
    ```
    What's next?

    - Expected responses in 3-7 business days
    - Run /job-status to check updates
    - Run /update-outcome when you hear back

    Would you like to:
    - Search for more jobs?
    - Draft LinkedIn outreach messages for these companies?
    - Review and improve the resume strategy based on prior outcomes?
    - Schedule a follow-up session?
    ```

## Rules
- Pause for operator guidance at every strategic moment (not just approval)
- If any step fails, report error and ask operator how to proceed
- Keep operator informed of progress throughout
- Never submit without explicit approval
