---
name: job-status
description: Dashboard of all applications with outcome metrics. Usage: /job-status
user_invocable: true
---

# Job Application Status

## Step 1: Load Data

1. Read `data/applications.json`
2. Read `data/jobs.json` to get job titles/companies for each application
3. Read `data/metrics/outcomes.json` for outcome data

## Step 2: Summary Dashboard

4. Show status counts:
   ```
   Application Summary
   Total: X | Submitted: X | Screening: X | Interview: X | Offer: X | Rejected: X | Skipped: X
   ```

5. Show application table:
   ```
   | # | Company | Title | Status | Platform | Submitted | Days Ago | ATS Score | Notes |
   ```

## Step 3: Outcome Metrics

6. If outcomes exist, compute and show:
   ```
   Outcome Metrics:
   - Callback rate: X% (Y interviews / Z submissions)
   - Avg days to first response: N days
   - Best performing strategy: [conservative/aggressive] (X% vs Y% callback)
   - Best performing platform: [greenhouse/lever/linkedin] (X% callback)
   - Best performing company type: [startup/growth/enterprise]
   ```

## Step 3.5: Diagnosis Progress (if diagnostic.json exists)

Show diagnosis-linked view:
```
Diagnosis Progress
━━━━━━━━━━━━━━━━━
Core problem identified: [from diagnostic.json]
Diagnosed on: [date]

Before diagnosis: [X]% callback rate ([Y] apps)
After diagnosis:  [Z]% callback rate ([W] apps)
Improvement: [N]x

Fix tracking:
| # | Fix | Status | Apps Tested | Callbacks | Rate | Verdict |
| 1 | Rewrite summary | Done | 8 | 3 | 37% | WORKING |
| 2 | Add keywords | Done | 7 | 1 | 14% | NEEDS REVISION |
| 3 | Separate resume | Pending | 0 | — | — | NOT TESTED |

Next action: Fix 2 needs revision. Fix 3 needs testing.
→ Run /diagnose to update assessment with new data
```

## Step 4: Recommendations

7. Generate actionable recommendations:
   ```
   Recommendations:
   - [N] applications submitted 7+ days ago with no response — consider follow-up
   - [Strategy X] outperforms [Strategy Y] by [Z]x — consider switching default
   - [Platform X] has higher callback rate — prioritize when possible
   - Cover letter applications have [X]% higher callback — write more cover letters
   ```

## Step 5: Actions

8. Offer next actions:
   ```
   Actions:
   - /update-outcome — Record interview, offer, or rejection
   - /find-jobs — Search for more positions
   - /full-pipeline — Run another application session
   ```

9. If user asks about a specific application, show full details including resume used, cover letter text, operator notes, and timeline.
