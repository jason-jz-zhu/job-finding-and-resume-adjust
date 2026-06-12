---
name: operator-dashboard
description: Operator dashboard for managing multiple clients, viewing metrics, and tracking revenue. Usage: /operator-dashboard
user_invocable: true
---

# Operator Dashboard

Multi-client management dashboard for operators serving job-seeking clients.

## Step 1: Load All Client Data

1. Scan `data/clients/` directory for all client folders
2. For each client folder, read:
   - `candidate.yaml` (name, target roles, plan)
   - `tier.json` (product tier, purchase, usage counters) if exists
   - `categories.json` (readiness scores, checklist progress, guarantee status) if exists
   - `applications.json` (application count, statuses)
   - `resumes.json` (resume count, latest tailoring)
   - `jobs.json` (job count)
3. Read `data/metrics/outcomes.json` for cross-client outcome data
4. Read `data/operator/revenue.json` if exists (billing info)

## Step 2: Show Overview Dashboard

Present this dashboard:

```
JobAgent Operator Dashboard
━━━━━━━━━━━━━━━━━━━━━━━━━━

CLIENTS (X active)
| # | Client       | Tier             | Apps | Interviews | Callback | Status    | Revenue |
|---|-------------|------------------|------|------------|----------|-----------|---------|
| 1 | John Smith   | Career Readiness | 24   | 8 (33%)    | 33%      | Active    | $699    |
| 2 | Sarah Lee    | Position Finder  | 15   | 5 (33%)    | 33%      | Active    | $149    |
| 3 | Mike Chen    | Career Readiness | 30   | 12 (40%)   | 40%      | Active    | $699    |
| 4 | Lisa Wang    | Position Finder  | 8    | 2 (25%)    | 25%      | New       | $49     |
...

GUARANTEE TRACKING (Tier 2 clients)
| Client     | Interviews | Required | Deadline   | Days Left | Conditions Met | Risk |
|-----------|------------|----------|------------|-----------|----------------|------|
| John Smith | 2          | 3        | 2026-05-31 | 18        | 5/6            | ⚠ Follow up |
| Mike Chen  | 4          | 3        | 2026-06-15 | 33        | 6/6            | ✓ Met |

UPGRADE OPPORTUNITIES (Tier 1 clients with low callbacks)
  - Sarah Lee: 64% readiness in target category, callback below Tier 2 average — suggest upgrade pitch

OVERALL METRICS
  Total clients: X active, Y completed, Z paused
  Total applications: N (this month: M)
  Overall callback rate: X%
  Best performing strategy: aggressive (45% vs 20% conservative)
  Best performing platform: Greenhouse (42% callback)
  Average days to response: 5.2

REVENUE
  This month: $X,XXX
  Last month: $X,XXX
  Average per client: $X,XXX/mo
  Your effective hourly rate: $XX/hr

RECENT ACTIVITY
  Today:    Generated 3 packages for John, 2 for Sarah
  Yesterday: Mike got interview at Google!
  2 days ago: Lisa onboarded, initial search completed
  3 days ago: Submitted 5 apps for Mike (Greenhouse API)

RECOMMENDATIONS
  - John: 3 apps sent 7+ days ago with no response — suggest follow-up
  - Sarah: Conservative strategy underperforming (15% callback). Switch to aggressive?
  - Mike: Strong momentum (40% callback). Keep current strategy.
  - Lisa: New client — schedule first tailoring session
```

## Step 3: Client Actions

Ask operator what they want to do:

```
Actions:
  [1-N]  Select a client to work on
  n      Onboard new client (/onboard-client)
  b      Batch search (search jobs for multiple similar clients at once)
  o      Update outcomes (/update-outcome)
  r      Revenue report
  p      Publish a playbook
  s      Strategy review (cross-client analysis)
  q      Exit dashboard
```

## Step 4: Client Detail View (when operator selects a client)

Switch to that client's context and show:

```
Client: John Smith — Senior Backend Engineer → Engineering Manager
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Plan: Premium ($1,200/mo) | Since: Mar 1 | Next billing: Apr 1
Target: Engineering Manager, Director of Engineering | Remote + NYC
Resume: data/clients/john/resumes/base.docx | Strategy: aggressive

APPLICATION PIPELINE
| # | Company   | Title          | Score | Status      | Submitted  | Days |
|---|-----------|---------------|-------|-------------|------------|------|
| 1 | Google    | Sr SRE         | 88    | Interview!  | Mar 20     | 8    |
| 2 | Stripe    | Staff Platform | 76    | Submitted   | Mar 22     | 6    |
| 3 | Airbnb    | EM, Infra      | 82    | Offer!      | Mar 18     | 10   |
| 4 | Meta      | L6 SWE         | 71    | Package rdy | —          | —    |
| 5 | Datadog   | Dir Eng        | 85    | Tailoring   | —          | —    |

METRICS FOR THIS CLIENT
  Apps sent: 24 | Interviews: 8 (33%) | Offers: 1
  Avg ATS score: 81 | Best: Airbnb (82, aggressive) → offer
  Strategy: aggressive works well for this client (40% callback)

ACTIONS FOR JOHN
  f  Find more jobs (/find-jobs with John's profile)
  t  Tailor resume for a job (/tailor-resume)
  p  Prepare application materials (/tailor-resume + /apply briefing)
  a  Apply to a job (/apply)
  d  Debrief interview (/debrief)
  u  Update an outcome (/update-outcome)
  c  Client communication (draft status update email)
  ←  Back to dashboard
```

## Step 5: Batch Search

When operator selects "b" (batch search):

```
Batch Search: Find jobs for multiple clients at once

Clients with similar profiles:
  John Smith — Engineering Manager (Remote + NYC)
  Mike Chen — Engineering Director (Remote)
  Lisa Wang — Senior Engineer → EM transition (Remote)

All targeting: engineering leadership, remote, $200K+

Search once, distribute to relevant clients?
```

If yes:
1. Run one search for "Engineering Manager" + "Director of Engineering" + "Senior Engineering Manager"
2. For each result, score relevance against each client's profile
3. Assign jobs to clients based on best fit
4. Save to each client's jobs.json

## Step 6: Revenue Report

When operator selects "r":

```
Revenue Report — March 2026
━━━━━━━━━━━━━━━━━━━━━━━━━━

CLIENTS
| Client       | Plan    | Monthly | Apps Generated | Apps Submitted | Status |
|-------------|---------|---------|----------------|----------------|--------|
| John Smith   | Premium | $1,200  | 30             | 24             | Active |
| Sarah Lee    | Standard| $800    | 20             | 15             | Active |
| Mike Chen    | Premium | $1,200  | 35             | 30             | Active |
| Lisa Wang    | Basic   | $500    | 10             | 8              | Active |

SUMMARY
  Active clients: 4
  Monthly revenue: $3,700
  Platform fee: -$99 (15% take on $3,700 = -$555 if on platform)
  Claude Code cost: -$200
  Net income: $2,846
  Hours this month: ~45
  Effective hourly rate: $63/hr

TREND
  Jan: $0 (building)
  Feb: $1,200 (1 client)
  Mar: $3,700 (4 clients)
  Projected Apr: $5,500 (6 clients at current growth)
```

## Step 7: Strategy Review

When operator selects "s":

```
Cross-Client Strategy Review
━━━━━━━━━━━━━━━━━━━━━━━━━━━

WHAT'S WORKING
  ✓ Aggressive tailoring: 42% callback (vs 18% conservative)
  ✓ Greenhouse/Lever package or API-assisted flow: 45% callback (highest submission path)
  ✓ Custom cover letters: 55% callback lift in tracked examples
  ✓ "Cost optimization" keyword: 52% callback when in top 3 bullets

WHAT'S NOT WORKING
  ✗ Conservative tailoring for startups: 12% callback (switch to aggressive)
  ✗ LinkedIn Easy Apply: 22% callback (lowest platform)
  ✗ Applications without cover letters: 26% callback (always include)
  ✗ Workday applications: 50% form completion failure rate

RECOMMENDATIONS
  1. Default all startup applications to aggressive tailoring
  2. Prioritize Greenhouse/Lever jobs over LinkedIn when possible
  3. Generate custom cover letters when the tracked data supports the lift
  4. For Workday companies, use Application Package mode (user self-submits)
  5. "Cost optimization" is the #1 keyword for EM roles — always include it
```

## Data Structure

Operator dashboard requires this directory structure:

```
data/
├── clients/
│   ├── john-smith/
│   │   ├── candidate.yaml
│   │   ├── tier.json          ← Product tier + purchase + usage
│   │   ├── categories.json    ← Readiness scores + checklist + guarantee
│   │   ├── resumes/
│   │   ├── jobs.json
│   │   ├── applications.json
│   │   └── resumes.json
│   ├── sarah-lee/
│   │   └── ...
│   └── ...
├── templates/
│   ├── tier1-client/          ← Starter tier.json + categories.json (Position Finder)
│   └── tier2-client/          ← Starter tier.json + categories.json (Career Readiness)
├── metrics/
│   └── outcomes.json          ← Cross-client outcome data
├── operator/
│   └── revenue.json           ← Revenue tracking (optional)
└── search_strategy.json       ← Current session strategy
```

If `data/clients/` doesn't exist, tell operator:
"No clients found. Run /onboard-client to add your first client, or create a directory structure under data/clients/{name}/."
