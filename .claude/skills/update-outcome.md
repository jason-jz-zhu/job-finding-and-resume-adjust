---
name: update-outcome
description: Track interview, offer, or rejection outcomes for applications. Usage: /update-outcome [app_id]
user_invocable: true
---

# Update Application Outcome

## Step 1: Show Applications

1. Read `data/applications.json`
2. Read `data/jobs.json` for job details
3. If app_id provided, select that application. Otherwise show all "submitted" applications:
   ```
   Submitted applications awaiting outcome:

   | # | App ID | Company | Title | Submitted | Days Ago |
   |---|--------|---------|-------|-----------|----------|
   | 1 | app_xx | Google  | SRE   | Mar 20    | 7 days   |
   | 2 | app_yy | Stripe  | Staff | Mar 22    | 5 days   |
   ```

## Step 2: Get Update (PAUSE)

4. Ask operator:
   ```
   Which application has an update? And what happened?
   Examples:
   - "Google got back — phone screen scheduled for next Tuesday"
   - "Rejected from Stripe, they said they're looking for more ML experience"
   - "Airbnb made an offer: $285K base + $50K RSU"
   - "Haven't heard from Amazon after 2 weeks — probably ghosted"
   - "I withdrew from Meta — found a better fit"
   Your update:
   ```

## Step 3: Parse and Record

5. Parse the outcome into a status:
   - "screening" — initial response, in process
   - "interview" — interview scheduled or completed
   - "offer" — offer received
   - "rejected" — explicitly rejected
   - "ghosted" — no response after 14+ days
   - "withdrawn" — candidate withdrew

6. Update `data/applications.json`:
   - Set new status
   - Add operator's notes
   - Set outcome timestamp

7. Append to `data/metrics/outcomes.json`:
   ```json
   {
     "app_id": "app_xxx",
     "company": "Google",
     "title": "SRE",
     "applied_at": "2026-03-20T...",
     "resume_strategy": "aggressive",
     "ats_score": 88,
     "outcome": "interview",
     "outcome_date": "2026-03-27T...",
     "days_to_response": 7,
     "notes": "Phone screen scheduled for Tuesday"
   }
   ```

## Step 3.5: Archive the Application

Every application with an outcome gets a permanent archive folder: `data/applications_archive/{company}_{role}/` (operator mode: `data/clients/{name}/applications_archive/...`). Lowercase, underscores for spaces. Postings expire and resumes get re-tailored — the archive preserves what was actually submitted, which is what any future diagnosis or interview prep must reference.

Create or update the folder with three files:

1. **Resume copy** — copy (never move) the submitted resume file from the application's `resume_file` path. If a copy already exists in the archive, leave it: the archived version is what was actually submitted, never overwrite it with a fresher tailored version.
2. **`job_posting.md`** — if it already exists, leave it. Otherwise save the full JD text from the job's `description` in `data/jobs.json`. If the description is empty, try fetching the job URL; if the posting is gone, ask the user to paste it or write a stub noting it is unavailable. Never reconstruct a posting from memory.
3. **`outcome.md`** — write or update:

   ```markdown
   # Outcome: {Company} — {Role}

   **Status:** screening | interview | offer | rejected | ghosted | withdrawn
   **App ID:** app_xxx
   **Resume strategy:** conservative | moderate | aggressive
   **Date resolved:** YYYY-MM-DD   <- only for final statuses

   ## Stages reached
   - [x] Submitted (YYYY-MM-DD)
   - [ ] Recruiter screen
   - [ ] Hiring manager interview
   - [ ] Technical/panel rounds
   - [ ] Offer

   ## Notes
   <dated entries, appended per update, never rewritten>
   ```

   Update rules: tick stage checkboxes as reached (with dates), append dated entries to Notes, set `Date resolved` only when the status is final (offer accepted, rejected, ghosted, withdrawn). Re-running this skill on the same application is idempotent — it appends new information, never duplicates or rewrites history.

**Boundary rule:** this skill writes data; it never interprets it. Calibration — turning outcome patterns into scoring adjustments — belongs to `/diagnose` (see Step 6).

## Step 4: Show Updated Metrics + Diagnosis Verification

8. If `data/diagnostic.json` exists, compare to pre-diagnosis baseline:
   ```
   Diagnosis Verification
   ━━━━━━━━━━━━━━━━━━━━━
   Before diagnosis: [X] callbacks / [Y] applications = [Z]% callback rate
   After diagnosis:  [A] callbacks / [B] applications = [C]% callback rate
   Improvement: [N]x

   Fix effectiveness:
   - Fix 1 (rewrite summary): applied to 8, 3 callbacks (37%) ← WORKING
   - Fix 2 (add keywords): applied to 7, 1 callback (14%) ← NEEDS REVISION
   - Fix 3 (separate resume): not yet tested
   ```

9. Also show general metrics:
   ```
   Updated Metrics:
   - Overall callback rate: X% (Y interviews or screenings / Z submissions)
   - This batch's callback rate: X%
   - Strategy breakdown:
     - Conservative: X/Y callbacks (Z%)
     - Aggressive: X/Y callbacks (Z%)
   - Platform breakdown:
     - Greenhouse API: X/Y (Z%)
     - Lever API: X/Y (Z%)
     - LinkedIn: X/Y (Z%)
   ```

10. Update `data/diagnostic.json` with post_diagnosis metrics.

## Step 5: Context-Specific Follow-up

9. If outcome is "offer":
   - Congratulate!
   - Ask for details: compensation, level, start date
   - Ask: "Want to withdraw other active applications?"

10. If outcome is "interview":
    - Ask: "When is the interview? Want me to help prepare?"
    - Suggest: review the JD again, practice common questions for this role

11. If outcome is "rejected":
    - Ask: "Did they give any feedback? Recording it helps improve future applications"
    - If feedback given, note what to do differently

12. If outcome is "ghosted":
    - Suggest: "Want me to draft a follow-up email?"

## Step 6: Calibration Handoff

Count the archived applications (`data/applications_archive/*/outcome.md`) with a **final** status — offer, rejected, ghosted, or withdrawn. In-progress applications (screening, interview) have no final signal yet and don't count.

Suggest re-running `/diagnose` when either condition is met:
- **3 or more** applications are resolved since the last diagnosis (`diagnosed_at` in `data/diagnostic.json`), or
- **2 or more** resolved applications share a pattern: same category rejected/ghosted twice, same resume strategy failing repeatedly, same platform going silent

```
You now have [N] resolved applications on record ([pattern observed, if any]).
Run /diagnose to fold them into your scoring calibration — it adjusts category
weights and strategy defaults based on what actually got callbacks, so
/find-jobs ranks future opportunities by real evidence instead of estimates.
```

Do **not** compute or write calibration data here — `/diagnose` owns that analysis. Writing it in two places would let them drift apart.
