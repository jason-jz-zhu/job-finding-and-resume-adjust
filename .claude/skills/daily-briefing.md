---
name: daily-briefing
description: Daily career intelligence briefing with job alerts, company news, referral opportunities, and follow-up reminders. Usage: /daily-briefing
user_invocable: true
---

# Daily Intelligence Briefing

Generate a personalized daily briefing with market intelligence, job opportunities, and action items.

## Step 1: Gather Data

1. Read user profile from `candidate.yaml` (or `data/clients/{name}/candidate.yaml`)
2. Read `data/jobs.json` for tracked jobs and target companies
3. Read `data/applications.json` for pending applications and follow-up timing
4. Read `data/metrics/outcomes.json` for callback patterns
5. Read `data/search_strategy.json` for target categories and preferences
6. Read optional opportunity data:
   - `data/network/linkedin_connections.csv` for user-exported 1st-degree connections
   - `data/contacts.json` for known contacts and likely hiring manager candidates
   - `data/hiring_signals.json` for previously discovered public hiring posts and company hiring notes

## Step 2: Scan for New Intelligence

7. **New Job Matches**: Call `scrape_jobs` for each target title. Compare results against existing jobs.json. Identify NEW postings not seen before. Score relevance and opportunity quality.

8. **Company Signals** (from what we can detect):
   - Are target companies posting MORE or FEWER jobs this week vs last week? (hiring surge or freeze signal)
   - Any target company jobs that have been posted for 20+ days? (urgency: may close soon)
   - Any target company jobs that were reposted? (previous candidate fell through — apply now)
   - Any saved public hiring-post snippets from `data/hiring_signals.json`?

9. **Warm Intro Opportunities**:
   - Match new/high-score jobs against `data/network/linkedin_connections.csv`
   - Surface companies where the user has a 1st-degree connection
   - Prefer engineering/product/data contacts over weak generic contacts
   - If `data/contacts.json` includes likely HMs, pair the connector with the HM target
   - Generate manual referral ask drafts; do not send messages automatically

10. **Follow-up Reminders**: Check applications.json for:
   - Applications submitted 5-7 days ago → "Time to follow up"
   - Applications submitted 14+ days ago with no update → "Likely ghosted. Update outcome?"
   - Interviews scheduled in next 3 days → "Prep reminder"

11. **Outcome Patterns** (if enough data exists):
   - Current callback rate vs last period
   - Which categories performing best/worst
   - Whether warm-intro applications outperform cold applications
   - Any strategy adjustments suggested by data

## Step 3: Present the Briefing

12. Format as a daily briefing:

```
Daily Briefing — [Date]
━━━━━━━━━━━━━━━━━━━━━━

NEW OPPORTUNITIES (X new matches)
| # | Opp | Fit | Title | Company | Warm Path | Action |
| 1 | 91 | 84 | EM Platform | Acme | Alice Zhang | Ask Alice before applying |
[Only show high-leverage matches. Others available via /find-jobs]

WARM INTRO OPPORTUNITIES
- Datadog Platform EM: 1 warm path found (Alice Zhang, Staff Engineer)
- Stripe Infrastructure: likely HM found, no warm path yet

ALERTS
- [Company X] posted 15 new eng roles this week (was 3 last week) → hiring surge
- [Company Y] removed 5 postings → possible hiring freeze
- [Target role at Company Z] reposted after 30 days → previous candidate dropped, apply NOW

ACTION ITEMS
- Ask Alice Zhang about Datadog Platform EM before applying
- Follow up: Google SRE (applied 7 days ago)
- Follow up: Stripe Platform (applied 5 days ago)
- Update outcome: Airbnb EM (applied 14 days ago, no response → ghosted?)
- Interview prep: Datadog onsite in 2 days

YOUR METRICS
- Applications this week: 5 sent
- Callbacks this week: 2 (40%)
- Overall callback rate: 33% (target: 30%+)
- Best performing: Growth SaaS category (45% callback)
- Warm intro callback rate: X% if enough data exists

EXPERT INPUT NEEDED
[Items flagged for expert judgment — see below]
```

## Step 4: Flag Items for Expert (PAUSE if expert available)

13. If running in operator mode (expert is present), flag items needing judgment:

```
EXPERT INPUT NEEDED:
1. Company X laid off 200 people (in client's target list)
   → Remove / Keep (backfill) / Wait 3 months?

2. New 92% match at Company Y (but client has never targeted this company)
   → Add to targets? Worth a custom cover letter?

3. New high-score role has a warm intro but lower JD match
   → Pursue because of warm path / skip because role fit is weak?

4. Client's callback rate dropped from 40% to 20% this week
   → Strategy adjustment? Different category emphasis?
```

Wait for expert input before finalizing the briefing.

14. If running in solo mode (no expert), present the briefing as-is and suggest actions the user can take.

## Step 5: Save State

15. Update `data/jobs.json` with any new jobs found and opportunity enrichment
16. Update `data/hiring_signals.json` if new low-risk hiring signals were found or manually provided
17. Log the briefing timestamp so tomorrow's briefing only shows NEW information
18. Record any expert decisions in `data/search_strategy.json`

## Data Sources

| Data | Source | Antibot Risk |
|------|--------|-------------|
| New job postings | jobspy MCP (scrape_jobs) | Medium (LinkedIn rate limits) |
| Job posting count changes | Compare today's scrape vs yesterday's | None (derived data) |
| Reposted jobs | Track job URLs across scrapes | None (derived data) |
| Warm intro paths | User-exported LinkedIn connections CSV | None (local user-provided data) |
| Likely hiring managers | `data/contacts.json` or approved third-party contact API | Low-Medium depending on provider |
| Public hiring posts | Public search snippets only, no LinkedIn login | Low |
| Follow-up reminders | data/applications.json timestamps | None (local data) |
| Callback patterns | data/metrics/outcomes.json | None (local data) |
| Layoff/hiring news | User-provided or manual check | None |

Note: For Phase 1, rely on jobspy, user-exported network data, and user-reported company news. Phase 2+ can add Google Custom Search, Apollo, People Data Labs, RSS feeds, layoffs.fyi, TechCrunch, and Crunchbase API for automated company intelligence.

## LinkedIn Safety Boundary

Do not use Playwright to log into LinkedIn for post search, people search, profile viewing, or messaging from this skill. Public hiring-post snippets may be used only when discovered through a general search provider and stored as URL + snippet + timestamp.
