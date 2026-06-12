# Implementation Plan: Phase 1 → Phase 3

## Current State

**What's built and working:**
- CLAUDE.md (agent playbook) — complete, 13 skills documented
- 13 skills: diagnose, find-jobs, tailor-resume, apply, full-pipeline, job-status, update-outcome, debrief, onboard-client, operator-dashboard, assess-readiness, ats-score, daily-briefing
- api-submitter MCP server (Greenhouse/Lever API POST) — 165 lines, 6 tests passing
- .mcp.json (jobspy + api-submitter + playwright) — configured
- candidate.yaml (real user profile) — filled
- JSON persistence files (jobs/applications/resumes/search_strategy/outcomes/contacts/hiring_signals) — schema defined
- Base resume DOCX — exists
- Category system (8 categories) — designed in product-tiers.md
- Harness test system — 18 scenarios, mock MCP server, evaluator checks
- Business report & market research — complete
- Stealth.js anti-detection for Playwright — created

**What's NOT tested:**
- No end-to-end run has ever happened
- jobspy MCP not verified to return real results
- Playwright MCP not verified to open browser
- /docx skill for resume generation not tested
- Resume reading/parsing not tested
- Readiness score not tested against real candidates
- Daily briefing data pipeline not tested
- No multi-client support implemented

---

## Phase 1: Solo Operator Validation (Week 1-4)

**Goal**: Help 5-10 people apply for jobs. Measure whether the workflow can reach a 30%+ callback rate. Collect testimonials.

### Step 1.0: Test Diagnosis (Day 1 — FIRST THING)

```
# In Claude Code, type:
/diagnose
```
- Upload sample resume (tests/harness/fixtures/sample_resume.txt) + paste a real JD
- Expected: 3-layer diagnostic report (ATS score, recruiter scan, positioning analysis)
- Verify: core problem identified, category scores shown, fix plan generated
- Verify: `data/diagnostic.json` created with correct schema

**This is the most important test. If diagnosis doesn't work, nothing else matters.**

### Step 1.1: Verify MCP Servers (Day 1)

**Test jobspy MCP:**
```
# In Claude Code, type:
Search for "Senior Engineering Manager" jobs in "New York, NY" on linkedin and indeed, show me 5 results
```
- Expected: Claude calls `scrape_jobs`, returns structured job data
- If fails: check `uvx jobspy-mcp-server` runs standalone
- Fix: may need `pip install jobspy-mcp-server` or adjust .mcp.json

**Test api-submitter MCP:**
```
# In Claude Code, type:
List the tools available from the api-submitter MCP server
```
- Expected: shows `submit_greenhouse` and `submit_lever` tools
- If fails: check `python mcp-servers/api-submitter/server.py` runs

**Test Playwright MCP:**
```
# In Claude Code, type:
Open https://boards.greenhouse.io in the browser
```
- Expected: Chromium window opens, Claude reads the page
- If fails: run `npx playwright install chromium`

**Done when**: All 3 MCP servers respond correctly.

### Step 1.2: Test Resume Reading (Day 1)

```
# In Claude Code, type:
Read my resume at data/resumes/Jiazhen Zhu - Latest - 2026.docx and show me:
1. Contact info
2. Professional summary
3. Skills list
4. Each job with company, title, dates, and bullets
```

- Expected: Claude reads DOCX and extracts structured content
- If DOCX reading fails: convert to PDF or TXT as fallback
- Note: Claude Code can read DOCX files natively

**Done when**: Claude can read and display all resume sections accurately.

### Step 1.3: Test Job Search End-to-End (Day 1-2)

```
# In Claude Code, type:
/find-jobs
```

- Expected: Claude reads candidate.yaml, searches all target titles, deduplicates, ranks, saves to data/jobs.json, shows table
- Verify: `data/jobs.json` has entries with correct schema
- Verify: No duplicate jobs (same company + title + location)
- Verify: Relevance scores make sense

**Fix any issues found.** Common problems:
- jobspy returns empty results → try different search terms or sites
- JSON write fails → check file permissions
- Dedup misses duplicates → Claude may need better instructions

**Done when**: `/find-jobs` returns 10+ ranked results saved to jobs.json.

### Step 1.4: Test Resume Tailoring (Day 2-3)

Pick a real job from Step 1.3 results. Note its job_id.

```
# In Claude Code, type:
/tailor-resume job_XXXXXXXX
```

- Expected: Claude reads JD + resume, analyzes gap, rewrites sections, shows diff, asks approval
- Verify: Summary was rewritten to match the role
- Verify: Skills were reordered (JD-matching skills first)
- Verify: Bullets were reworded with JD keywords
- Verify: NO fabrication (companies, titles, dates unchanged)
- Verify: ATS score shown (before/after)

**Then test DOCX generation:**
```
# After approving the tailored resume:
Generate a DOCX file with this tailored resume and save it to data/resumes/
```

- Expected: New DOCX file created in data/resumes/
- Verify: Open the DOCX and check formatting is professional
- If /docx skill doesn't work well: Claude can use python-docx via Bash tool as fallback

**Done when**: Tailored DOCX exists with correct content and good formatting.

### Step 1.5: Test Application Submission — API (Day 3)

Find a Greenhouse or Lever job from search results.

```
# In Claude Code, type:
/apply job_XXXXXXXX
```

- Expected for Greenhouse: Claude calls `submit_greenhouse` with resume + contact info
- Expected for Lever: Claude calls `submit_lever` with resume + contact info
- Verify: API returns 200/201
- Verify: `data/applications.json` updated with status "submitted"

**If no Greenhouse/Lever jobs found**: Use a test job board URL or skip to browser test.

**Done when**: At least 1 API submission succeeds and is tracked in applications.json.

### Step 1.6: Test Application Submission — Browser (Day 3-4)

Find a LinkedIn job with Easy Apply.

```
# In Claude Code, type:
/apply job_XXXXXXXX
```

- Expected: Browser opens, Claude reads form, fills fields, uploads resume, shows screenshot, asks approval
- Test: When Claude shows screenshot, say "looks good, submit"
- Verify: Submission completes, confirmation captured
- Verify: applications.json updated

**If CAPTCHA appears**: Solve it manually in browser window, tell Claude "continue"

**Done when**: At least 1 browser submission completes with user approval.

### Step 1.7: Test Full Pipeline (Day 4-5)

```
# In Claude Code, type:
/full-pipeline
```

- Expected: All 4 phases run in sequence with approval gates
- Count: How many jobs found → tailored → approved → submitted
- Measure: Time per application (target: 15-30 min including approval)
- Note: Any failures, errors, or awkward interactions

**Done when**: Full pipeline completes for at least 3 jobs end-to-end.

### Step 1.8: Fix Issues & Polish (Day 5-7)

Based on Steps 1.1-1.7, fix everything that broke:

| Common Issue | Fix |
|-------------|-----|
| jobspy returns no results | Try different sites, broaden search terms |
| DOCX generation formatting bad | Improve Claude's instructions in tailor-resume skill |
| Browser fills wrong fields | Add platform-specific hints to CLAUDE.md |
| JSON schema inconsistencies | Standardize in CLAUDE.md, fix any drift |
| Slow performance | Reduce results_wanted, limit description length |
| Claude forgets to save to JSON | Strengthen skill instructions |

**Done when**: Full pipeline works reliably 3 times in a row without errors.

### Step 1.8a: Test ATS Score (Day 5-6)

```
/ats-score
```
- Paste a resume + JD
- Verify: 0-100 score with breakdown (keyword match, skills, experience, formatting)
- Verify: Shows matched keywords, missing keywords, weak mentions
- Verify: Shows quick fixes with estimated score improvement

### Step 1.8b: Test Readiness Assessment (Day 6)

```
/assess-readiness
```
- Expected: identifies 2-4 target categories from candidate.yaml
- Verify: per-category score (0-100) with 5-dimension breakdown
- Verify: shows top 3 gaps per category with fix suggestions
- Verify: comparison table if multiple categories

### Step 1.8c: Test Daily Briefing (Day 6-7)

```
/daily-briefing
```
- Expected: scans for new jobs, checks pending applications, generates briefing
- Verify: shows new matching positions
- Verify: shows follow-up reminders for pending applications
- Verify: flags items for expert input (if in operator mode)

### Step 1.9: Help First 5 People (Week 2-3)

Now use the validated system to help real people:

1. **Collect their info**: Have them fill out a candidate.yaml (copy template)
2. **Get their resume**: DOCX or PDF in data/resumes/
3. **Run the pipeline**: `/find-jobs` → `/tailor-resume` → get their approval → `/apply`
4. **Track results**: For each person, record:
   - Jobs applied to (count, companies, platforms)
   - Resume changes made
   - Interview callbacks received
   - Time spent per application
   - Client satisfaction (1-5 scale + written feedback)

**Data collection template** (track in a spreadsheet):

| Client | Jobs Applied | Interviews | Callback Rate | Satisfaction | Testimonial |
|--------|-------------|------------|---------------|-------------|-------------|
| Person 1 | 15 | ? | ?% | ?/5 | "..." |
| Person 2 | 12 | ? | ?% | ?/5 | "..." |

**Done when**: 5 people helped, 50+ total applications, callback data collected.

### Step 1.10: Open Source (Week 3-4)

Prepare the repo for public:

**TODO:**
- [ ] Remove personal data from candidate.yaml (replace with template)
- [ ] Remove real resume from data/resumes/ (add sample_resume.docx)
- [ ] Clean data/*.json (ensure empty)
- [ ] Write README.md with setup instructions
- [ ] Add LICENSE (MIT or Apache 2.0)
- [ ] Create GitHub repo, push code
- [ ] Write launch post (LinkedIn, Reddit r/jobs, Hacker News)

**README.md should include:**
- What it does (1 paragraph)
- Architecture diagram
- Setup instructions (5 steps)
- Usage examples (screenshots/GIFs)
- Available slash commands
- Link to business report

**Done when**: Public GitHub repo with stars > 0 and at least 1 external user.

---

## Phase 2: Charge & Grow (Week 5-12)

**Goal**: 8-10 paying clients at $500-1,500/mo. Recruit 2-3 operators. Build multi-client support.

### Step 2.1: Multi-Client Data Structure (Week 5)

Create `data/clients/` directory pattern:

```
data/
├── clients/
│   ├── john-smith/
│   │   ├── candidate.yaml      ← John's profile
│   │   ├── resumes/
│   │   │   ├── base.docx       ← John's original resume
│   │   │   └── tailored_google_2026-04-01.docx
│   │   ├── jobs.json           ← John's job search results
│   │   ├── applications.json   ← John's application tracking
│   │   └── resumes.json        ← John's resume metadata
│   ├── sarah-lee/
│   │   ├── candidate.yaml
│   │   ├── resumes/
│   │   ├── jobs.json
│   │   ├── applications.json
│   │   └── resumes.json
│   └── ...
├── operators/
│   └── operators.json          ← Operator registry
└── metrics/
    └── outcomes.json           ← Cross-client outcome tracking
```

**Implementation:**
- [ ] Create `data/clients/` directory with example structure
- [ ] Create onboarding template: `data/templates/new-client/` with empty candidate.yaml + empty JSONs
- [ ] Update CLAUDE.md: add "Multi-Client Mode" section explaining how to switch clients
- [ ] Update all 13 skills to support a `client` argument: `/find-jobs --client john-smith`

**Effort**: 4-6 hours

### Step 2.2: Update Skills for Multi-Client (Week 5)

Each skill needs to know which client it's working for:

**find-jobs.md** change:
```
Before: Read `data/config/candidate.yaml`
After:  Read `data/clients/{client}/candidate.yaml`
        (if no client specified, ask user which client)
```

Same pattern for all 13 skills (diagnose, find-jobs, tailor-resume, apply, full-pipeline, job-status, update-outcome, debrief, assess-readiness, ats-score, daily-briefing, onboard-client, operator-dashboard).

**New skill: switch-client.md**
```
1. List all directories in data/clients/
2. Show numbered list of clients
3. User picks a number
4. Set current client context for subsequent commands
```

**Effort**: 3-4 hours

### Step 2.3: Outcome Tracking (Week 5-6)

Create `data/metrics/outcomes.json` to track cross-client results:

```json
[
  {
    "client_id": "john-smith",
    "job_id": "job_xxx",
    "company": "Google",
    "title": "Sr Engineer",
    "applied_at": "2026-04-01",
    "resume_strategy": "moderate",
    "ats_score": 78,
    "outcome": "interview",
    "outcome_date": "2026-04-10",
    "notes": "Phone screen scheduled"
  }
]
```

**New skill: /update-outcome**
```
1. Read data/clients/{client}/applications.json
2. Show list of submitted applications
3. User selects one, provides outcome (interview/rejected/offer/ghosted)
4. Save to data/metrics/outcomes.json
5. Update applications.json status
```

**Why**: This data becomes the moat. Over time you know: "This JD + this resume strategy = X% interview rate."

**Effort**: 3-4 hours

### Step 2.3a: Category System Implementation (Week 5-6)

Implement the category-based package system:

- [ ] Create category taxonomy config: `data/config/categories.yaml` with 8 categories (keywords, positioning, example companies per category)
- [ ] Update `/find-jobs` to group results by category after ranking
- [ ] Update `/tailor-resume` to generate ONE resume per category (not per job)
- [ ] Create per-company cover letter generation within a category
- [ ] Update file structure to use `categories/{category-name}/companies/{company}/`
- [ ] Update `/assess-readiness` to score per-category (Lite: AI-only, Full: expert-reviewed)

**Effort**: 6-8 hours

### Step 2.3b: Daily Intelligence Pipeline (Week 6)

Set up the daily briefing data pipeline:

- [ ] Implement job freshness tracking (compare today's scrape vs yesterday's in jobs.json)
- [ ] Implement repost detection (same company+title reappearing after removal)
- [ ] Implement follow-up reminders (5-day, 14-day thresholds from applications.json)
- [ ] Implement outcome credit incentive ("report outcome → 1 free cover letter")
- [ ] Test `/daily-briefing` with real data for 5 days
- [ ] Add expert prompt flags to daily briefing output

**Effort**: 4-6 hours

### Step 2.3c: Opportunity Search + Warm Intro Ranking (Week 6)

Upgrade `/find-jobs` from a job list to an opportunity ranking system:

- [ ] Add optional `data/network/linkedin_connections.csv` input from the user's manual LinkedIn export
- [ ] Add `data/contacts.json` for known recruiters, likely hiring managers, and approved Apollo/PDL exports
- [ ] Add `data/hiring_signals.json` for public hiring-post snippets, reposts, and company hiring notes
- [ ] Update `/find-jobs` to compute `opportunity_score` from role fit, company fit, hiring signal, warm intro path, and HM confidence
- [ ] Add "Fast / Opportunity / Deep" search depth options
- [ ] Generate manual referral ask drafts when warm intro paths exist
- [ ] Keep LinkedIn automation out of this workflow: no logged-in LinkedIn scraping, profile viewing, or messaging

**Effort**: 4-6 hours for local-data MVP; +3-5 hours if adding Apollo/PDL API integration.

### Step 2.4: Client Onboarding Workflow (Week 6)

**New skill: /onboard-client**
```
1. Ask: client name, email, target roles, location, salary range
2. Create data/clients/{name}/ directory
3. Copy template candidate.yaml, fill with answers
4. Ask user to place resume file in data/clients/{name}/resumes/
5. Parse resume and show summary for verification
6. Run /find-jobs for initial search
7. Show results and ask which jobs to start tailoring
```

**Effort**: 3-4 hours

### Step 2.5: CLI Wrapper with Claude Agent SDK (Week 6-8)

Build a simple Python CLI that wraps Claude Code for multi-client management:

```python
# jobagent.py (~200 lines)
# Uses claude-agent-sdk to run skills programmatically

$ python jobagent.py

JobAgent v0.2
━━━━━━━━━━━━
Clients: 8 active

1. John Smith    - 12 apps, 4 interviews (33%)
2. Sarah Lee     - 8 apps, 2 interviews (25%)
3. Mike Chen     - 15 apps, 6 interviews (40%)
...

Commands:
  [1-8]  Select client
  n      New client onboarding
  s      Search jobs for selected client
  t      Tailor resume for a job
  a      Apply to approved jobs
  d      Dashboard (all clients)
  q      Quit

>
```

**Implementation:**
- [ ] Install `claude-agent-sdk`: `pip install claude-agent-sdk`
- [ ] Create `jobagent.py` — interactive CLI with client selection
- [ ] Each command maps to a `/skill` call via the SDK
- [ ] Show aggregated metrics across all clients

**Effort**: 12-16 hours

### Step 2.6: Start Charging (Week 7-8)

**Pricing to test:**
- $500/mo: 20 tailored applications + tracking
- $1,000/mo: 40 tailored applications + cover letters + tracking
- $1,500/mo: Unlimited applications + weekly strategy calls

**Payment**: Start with simple invoicing (Stripe invoice links or PayPal). No need for automated billing yet.

**Onboarding checklist per client:**
- [ ] 30-min intake call (understand goals, target roles, preferences)
- [ ] Collect resume (DOCX) + LinkedIn URL
- [ ] Fill candidate.yaml together
- [ ] Run initial job search, review together
- [ ] Agree on # of applications per week
- [ ] Set check-in schedule (weekly)

**Done when**: 3+ paying clients, positive feedback, no refund requests.

### Step 2.7: Recruit First Operators (Week 8-10)

**Who to recruit:**
- Friends/colleagues in other industries (finance, product, healthcare, data)
- People who are already doing informal career coaching
- Laid-off recruiters / HR professionals looking for income

**What they get:**
- Access to the tools (git repo + setup guide)
- 1-hour training session
- Ongoing Slack/Discord support
- 50% revenue share for first 3 months → 85% after (you keep 15%)

**Operator onboarding:**
- [ ] Create `docs/operator-guide.md` — step-by-step setup + usage
- [ ] Create training video (screen recording of full pipeline)
- [ ] Set up shared Slack channel for operators
- [ ] Create `docs/pricing-guide.md` — suggested pricing by industry/level

**Done when**: 2+ operators serving their own clients.

### Step 2.8: Publish Case Studies (Week 10-12)

For each successful client:
- [ ] Get permission to share their story
- [ ] Write case study: situation → approach → results
- [ ] Include metrics: # apps, # interviews, time to offer
- [ ] Publish on LinkedIn, personal blog, Reddit

**Template:**
```
"[Client name] was a [role] looking for [target role].
After [X weeks] using JobAgent, they applied to [N] positions
with tailored resumes and received [Y] interview callbacks ([Z]% rate).
They accepted an offer at [Company] for [salary]."
```

**Done when**: 3+ published case studies with real metrics.

---

## Phase 3: Operator Platform (Week 13-24)

**Goal**: 20+ operators, client dashboard, operator marketplace, $50-100K/mo revenue.

### Step 3.1: Platform Architecture Decision (Week 13)

Choose tech stack for the web platform:

| Option | Stack | Effort | Trade-off |
|--------|-------|--------|-----------|
| A. Simple | Next.js + Supabase (Postgres) + Stripe | 6-8 weeks | Fast to build, limited customization |
| B. Standard | Next.js + FastAPI + PostgreSQL + Stripe | 8-12 weeks | More flexible, more work |
| C. No-code MVP | Retool + Airtable + Stripe | 2-3 weeks | Fastest, least scalable |

**Recommendation**: Option C for initial MVP (validate demand), then migrate to Option A.

### Step 3.2: Operator Dashboard MVP (Week 13-16)

**Core screens:**

**1. Client List**
```
| Client       | Status | Apps Sent | Interviews | Last Active |
|-------------|--------|-----------|------------|-------------|
| John Smith   | Active | 24        | 8 (33%)    | Today       |
| Sarah Lee    | Active | 15        | 5 (33%)    | Yesterday   |
| Mike Chen    | Paused | 30        | 10 (33%)   | 3 days ago  |
```

**2. Client Detail**
- Profile info (from candidate.yaml)
- Application list with status
- Resume versions (base + tailored)
- Outcome metrics (callback rate, time-to-interview)
- Action buttons: Search Jobs, Tailor Resume, Apply

**3. Analytics**
- Total clients: X
- Total applications: Y
- Overall callback rate: Z%
- Revenue this month: $X
- Top performing resume strategies

**Implementation:**
- [ ] Database schema (PostgreSQL): clients, operators, applications, resumes, outcomes
- [ ] API endpoints: CRUD for all entities
- [ ] Frontend: 3 screens above
- [ ] Auth: operator login (email + password or Google OAuth)
- [ ] Deploy: Vercel (frontend) + Railway/Fly.io (backend)

**Effort**: 60-80 hours (2-3 weeks, 1-2 engineers)

### Step 3.3: Client-Facing Portal (Week 16-18)

Clients see their own dashboard:

```
Welcome, John! Here's your job search status:

Applications: 24 sent | 8 interviews (33%) | 2 offers

Recent Activity:
✓ Google - Sr Engineer - Interview scheduled Apr 15
✓ Stripe - Staff Engineer - Applied yesterday
⏳ Airbnb - Engineering Manager - Resume tailoring in progress

[Approve Pending Resumes] [View All Applications] [Message Your Agent]
```

**Implementation:**
- [ ] Client auth (invite link from operator)
- [ ] Read-only view of their applications/resumes
- [ ] Approval workflow: client reviews tailored resume → approves/requests changes
- [ ] Messaging: simple chat between client and operator

**Effort**: 40-60 hours

### Step 3.4: Billing Integration (Week 18-20)

**Stripe integration:**
- [ ] Operator creates pricing plans (e.g., $500/mo, $1000/mo, $1500/mo)
- [ ] Client subscribes via Stripe Checkout link
- [ ] Platform takes 15% → pays operator 85%
- [ ] Monthly invoicing + payout via Stripe Connect
- [ ] Cancellation / refund handling

**Effort**: 20-30 hours

### Step 3.5: Operator Marketplace (Week 20-22)

Public page where job seekers find operators:

```
Find Your Career Agent
━━━━━━━━━━━━━━━━━━━━━

Filter by: [Industry ▾] [Level ▾] [Location ▾]

┌─────────────────────────────────┐
│ Jiazhen Zhu                     │
│ Engineering Leadership          │
│ ★★★★★ (12 reviews)             │
│ 33% interview rate | 45 clients │
│ $1,000/mo                       │
│ [View Profile] [Book Intro]     │
└─────────────────────────────────┘
```

**Implementation:**
- [ ] Operator profile pages (bio, industry, pricing, reviews, metrics)
- [ ] Client reviews & ratings
- [ ] Search/filter by industry, level, location
- [ ] Booking / inquiry form
- [ ] SEO optimization (rank for "engineering career agent", etc.)

**Effort**: 40-50 hours

### Step 3.6: Operator Training Program (Week 22-24)

**Certification program:**
- [ ] Video course: 5 modules × 20 min each
  1. Platform setup & tools
  2. Client onboarding best practices
  3. Resume tailoring strategies
  4. Job search & application workflow
  5. Client management & retention
- [ ] Written guide: `docs/operator-guide.md` (expanded)
- [ ] Certification quiz (ensures operators understand the tools)
- [ ] Badge on marketplace profile: "Certified JobAgent Operator"

**Effort**: 20-30 hours (content creation)

---

## Timeline Summary

```
Week 1-2:   Step 1.1-1.7   Test everything end-to-end
Week 2-3:   Step 1.8-1.9   Fix issues, help first 5 people
Week 3-4:   Step 1.10      Open source, launch post
Week 5-6:   Step 2.1-2.4   Multi-client support, onboarding skill
Week 6-8:   Step 2.5       CLI wrapper
Week 7-8:   Step 2.6       Start charging
Week 8-10:  Step 2.7       Recruit operators
Week 10-12: Step 2.8       Case studies
Week 13:    Step 3.1       Architecture decision
Week 13-16: Step 3.2       Operator dashboard
Week 16-18: Step 3.3       Client portal
Week 18-20: Step 3.4       Billing
Week 20-22: Step 3.5       Marketplace
Week 22-24: Step 3.6       Training program
```

## Go/No-Go Gates

| Gate | Criteria | When |
|------|----------|------|
| **Phase 1 → Phase 2** | 30%+ callback rate across 5 clients, 3+ testimonials | End of Week 4 |
| **Phase 2 → Phase 3** | 8+ paying clients, $4K+/mo revenue, 2+ operators active | End of Week 12 |
| **Phase 3 → Phase 4** | 20+ operators, $50K+/mo revenue, client NPS > 40 | End of Week 24 |

If any gate fails, stop and iterate on the current phase before proceeding.
