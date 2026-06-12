# JobAgent User Guide

An AI-powered job application agent that searches for jobs, tailors your resume, and applies on your behalf — with you in the driver's seat for all strategic decisions.

---

## Table of Contents

1. [Quick Start](#1-quick-start)
2. [Setup](#2-setup)
3. [Your First Session](#3-your-first-session)
4. [Commands Reference](#4-commands-reference)
5. [The Full Workflow](#5-the-full-workflow)
6. [How to Give Strategic Guidance](#6-how-to-give-strategic-guidance)
7. [Warm Intro Setup](#7-warm-intro-setup)
8. [Tracking Results](#8-tracking-results)
9. [Tips & Best Practices](#9-tips--best-practices)
10. [Troubleshooting](#10-troubleshooting)

---

## 1. Quick Start

```bash
# 1. Clone the repo
git clone <repo-url>
cd job-finding-and-resume-adjust

# 2. Install dependencies
pip install -e ".[dev]"
npx playwright install chromium

# 3. Set up your profile
#    Edit data/config/candidate.yaml with your info

# 4. Place your resume
#    Copy your DOCX/PDF resume to data/resumes/

# 5. Start
claude
```

Then type `/full-pipeline` and follow the prompts.

---

## 2. Setup

### 2.1 Prerequisites

- Python 3.11+
- Node.js 18+ (for Playwright and jobspy MCP)
- [Claude Code](https://claude.ai/code) installed and authenticated
- Your resume in DOCX or PDF format

### 2.2 Install Dependencies

```bash
pip install -e ".[dev]"
npx playwright install chromium
```

### 2.3 Configure Your Profile

Edit `data/config/candidate.yaml`:

```yaml
# Your info
candidate:
  name: "Your Full Name"
  email: "your@email.com"
  phone: "+1 (555) 123-4567"
  location: "New York, NY"
  linkedin_url: "https://linkedin.com/in/yourprofile"
  github_url: ""
  website: ""

# Your resume file
resume:
  file: "data/resumes/Your Name - Resume.docx"
  tailoring_strategy: "moderate"    # conservative | moderate | aggressive

# What jobs to search for
search:
  titles:
    - "Senior Software Engineer"
    - "Staff Engineer"
  locations:
    - "Remote"
    - "San Francisco, CA"
  remote_only: false
  job_type: "fulltime"
  sites:
    - linkedin
    - indeed
    - glassdoor
    # google and zip_recruiter are currently broken in jobspy — do not enable
  hours_old: 72                     # Only jobs posted within last 72 hours
  results_per_query: 30
  excluded_companies: []            # e.g., ["Amazon", "Meta"]

# Your application details
application:
  work_authorization: "US Authorized"
  visa_sponsorship_needed: false
  salary_expectation: 200000
  willing_to_relocate: false
  years_of_experience: 10
  education_level: "BS"

# Safety settings (recommended defaults)
safety:
  max_applications_per_day: 15
  delay_between_applications_seconds: 180
  require_screenshot_approval: true
  require_approval_before_submit: true
```

### 2.4 Place Your Resume

Copy your resume file to `data/resumes/` and make sure the path matches `resume.file` in candidate.yaml.

### 2.5 Verify Setup

```bash
# Run tests to check everything is configured
python -m pytest tests/ -v

# Start Claude Code
claude

# Then type:
Read my candidate.yaml and confirm my profile looks correct
```

### 2.6 Optional: Enable Warm Intro Ranking

`/find-jobs` can rank opportunities higher when you already know someone at the company. To enable this without LinkedIn automation:

1. Export your 1st-degree LinkedIn connections from LinkedIn's data export page.
2. Save the CSV as `data/network/linkedin_connections.csv`.
3. Optional: add known recruiters, hiring managers, or Apollo/People Data Labs exports to `data/contacts.json`.

The agent uses these local files for matching. It does not log into LinkedIn, scrape profiles, or send messages automatically.

---

## 3. Your First Session

Open Claude Code in the project directory:

```bash
cd job-finding-and-resume-adjust
claude
```

### Step 1: Diagnose (START HERE)

Type:
```
/diagnose
```

Upload your resume and paste 2-3 target job descriptions. The agent will analyze 3 layers:
- **Layer 1 (ATS)**: Are your keywords matching? What's missing?
- **Layer 2 (Recruiter)**: Can a recruiter see your value in 11 seconds?
- **Layer 3 (Positioning)**: Does your resume tell the right story for these roles?

You'll get a diagnostic report with your core problem and a prioritized fix plan.

### Step 2: Search for Jobs

Type:
```
/find-jobs
```

The agent will:
1. Show your current search settings
2. Ask which search depth you want:
   - `Fast search`: jobs only
   - `Opportunity search`: jobs + hiring signals + warm intro paths (default)
   - `Deep search`: top jobs + likely hiring manager discovery when contact data is available
3. **Ask you**: "Any targeting adjustments?"

   You can say things like:
   - `Go with current settings`
   - `Only remote roles`
   - `Skip Amazon and Oracle, add "Tech Lead" as a title`
   - `Raise salary floor to $180K`

4. Search across all configured job sites
5. Remove duplicates, rank by role fit and opportunity quality
6. Match jobs against your local connection/contact data if available
7. Show results grouped by company type, work model, match quality, and opportunity leverage
8. **Ask you**: "Does this distribution match your strategy?"

   You can say:
   - `Looks good, let's go with the top 10`
   - `Drop all onsite roles, show me remote only`
   - `Focus on the startup roles`

9. **Ask you**: "Which jobs to prepare applications for?"

   You can say:
   - `Top 5`
   - `Jobs 1, 3, 5, 8`
   - `All above score 75`

### Step 3: Tailor Your Resume

For each job you selected, type:
```
/tailor-resume job_XXXXXXXX
```
(Replace with the actual job ID from search results)

The agent will:
1. Analyze the job description — show which keywords appear, which are in your resume, which are missing
2. **Ask you**: "Which areas should I prioritize?"

   You can say:
   - `Emphasize distributed systems and cost optimization`
   - `Play up my leadership experience, this is a management role`
   - `De-emphasize the legacy migration project`
   - `Keep it conservative, this is a traditional finance company`

3. Generate two options:
   - **Option A (Conservative)**: Light edits, +5-10 ATS score
   - **Option B (Aggressive)**: Major rewrites, +15-25 ATS score
4. Show side-by-side comparison with reasoning
5. **Ask you**: "Which option?"

   You can say:
   - `Option B`
   - `Option B summary but keep Option A bullets`
   - `Option A but add Kubernetes to skills`

6. Generate a tailored DOCX resume and save it

### Step 4: Apply

Type:
```
/apply job_XXXXXXXX
```

The agent will:
1. Show a pre-apply briefing: application method, resume being used, all field values
2. **Ask you**: "Any adjustments before submitting?"

   You can say:
   - `Submit` (proceed as-is)
   - `Write a cover letter about my infrastructure scaling experience`
   - `Skip this one, I changed my mind`
   - `Reach out to the hiring manager on LinkedIn first`
   - `Add my GitHub URL: github.com/myprofile`

3. Prepare or submit the application:
   - **Greenhouse/Lever**: Tries API submission when available; if it fails, use the package or browser fallback
   - **LinkedIn/Indeed/Workday**: Opens a browser only if you choose browser mode, fills the form, and shows you a screenshot
4. **For API/browser submissions**: Shows confirmation or filled form screenshot → asks "Ready to submit?"
5. Records the application in your tracking data

### Step 5: Track Results

When you hear back from companies:
```
/update-outcome
```

The agent shows your submitted applications. Tell it what happened:
- `Google got back — phone screen next Tuesday`
- `Rejected from Stripe, they wanted more ML experience`
- `Offer from Airbnb at $285K`
- `Haven't heard from Meta in 2 weeks`

Check your dashboard anytime:
```
/job-status
```

---

## 4. Commands Reference

### Core Workflow

| Command | What It Does | When to Use |
|---------|-------------|-------------|
| `/find-jobs` | Search for jobs, deduplicate, rank by opportunity quality, and surface warm intro paths | Start of each session |
| `/tailor-resume <job_id>` | JD analysis, Option A/B, expert-guided resume rewrite | After selecting jobs to pursue |
| `/apply <job_id>` | Pre-apply briefing, submission guide, optional API/browser submission | After resume is tailored and approved |
| `/full-pipeline` | Run all phases end-to-end with strategic checkpoints | When you want the complete workflow |

### Assessment & Scoring

| Command | What It Does | When to Use |
|---------|-------------|-------------|
| `/ats-score` | Check resume ATS compatibility vs a JD (0-100 score + gaps) | Before tailoring, to see where you stand |
| `/assess-readiness` | Per-category readiness score with improvement plan | At the start, to diagnose and plan |

### Tracking & Intelligence

| Command | What It Does | When to Use |
|---------|-------------|-------------|
| `/job-status` | Application dashboard + outcome metrics + recommendations | Anytime, to check progress |
| `/update-outcome` | Record interview/offer/rejection, compute callback rate | When you hear back from a company |
| `/debrief` | Record interview notes, concerns, and next-round prep | After an interview |
| `/daily-briefing` | Daily intelligence: new jobs, company signals, follow-up reminders | Daily, to stay on top of opportunities |

### Operator Mode (for experts managing multiple clients)

| Command | What It Does | When to Use |
|---------|-------------|-------------|
| `/onboard-client` | Structured intake for a new job seeker | When starting with a new client |
| `/operator-dashboard` | Multi-client management, metrics, revenue tracking | Daily, to manage all clients |

### Natural Language Also Works

You don't have to use slash commands. You can just say:

```
Find me remote senior engineer roles in NYC
Tailor my resume for the Google job
Apply to the top 3 jobs
What's my application status?
The Stripe interview went well, got to round 2
What's my ATS score for this resume against the Datadog JD?
How ready am I for growth-stage infrastructure roles?
Show me today's briefing
```

---

## 5. The Full Workflow

Type `/full-pipeline` to run everything in one session:

```
Phase 0: Strategy Session
  → "What's your goal for today?"

Phase 1: Search
  → Find jobs, deduplicate, rank
  → "Which jobs to pursue?"

Phase 2: Tailor
  → For each job: analyze JD, tailor resume, show options
  → "Option A or B?"

Phase 2.5: Checkpoint
  → "7 resumes ready. Proceed with all?"

Phase 3: Apply
  → For each: show briefing, submit (API or browser)
  → "Ready to submit?" (for each one)

Phase 4: Report
  → Session summary with all applications

Phase 5: Check-in
  → "What's next? More searching? Follow-up?"
```

A typical session takes **30-60 minutes** for 5-7 applications.

---

## 6. How to Give Strategic Guidance

The agent is autonomous — it does all the work. But it pauses at key moments for your expert judgment. Here's what to say at each pause:

### Job Search Targeting

| If you want... | Say this |
|----------------|----------|
| Remote only | "Only remote roles" |
| Exclude companies | "Skip Amazon, Meta, and Oracle" |
| Add job titles | "Also search for VP Engineering and Tech Lead" |
| Salary filter | "Only jobs above $200K" |
| Company stage | "Focus on Series B-D startups" |
| Industry focus | "Prioritize fintech and healthtech" |
| Geographic focus | "NYC and SF only, no other cities" |
| Keep defaults | "Go" or "Looks good" |

### Resume Tailoring

| If you want... | Say this |
|----------------|----------|
| Emphasize a skill | "Emphasize distributed systems and Kubernetes" |
| De-emphasize something | "De-emphasize the legacy Java work" |
| Match a theme | "This JD cares about cost optimization — lead with my cost reduction wins" |
| Play it safe | "Keep it conservative, just reorder skills" |
| Go aggressive | "Full rewrite, maximize the ATS score" |
| Hybrid approach | "Option B summary but Option A bullets" |
| Highlight a project | "Make the data pipeline project more prominent" |

### Application Strategy

| If you want... | Say this |
|----------------|----------|
| Custom cover letter | "Write a cover letter about my team scaling experience" |
| LinkedIn outreach | "Draft a message to the hiring manager" |
| Skip a job | "Skip this one, not a good culture fit" |
| Change timing | "Wait until Monday to submit this one" |
| Add info | "Add my GitHub: github.com/myprofile" |
| Apply to more roles | "Also apply to the other open role at this company" |
| Just submit | "Submit" or "Go ahead" |

### Pipeline Checkpoints

| If you want... | Say this |
|----------------|----------|
| Proceed with all | "Go ahead with all 7" |
| Partial batch | "Only do the API submissions today, save LinkedIn for tomorrow" |
| Skip some | "Skip the Workday ones, those forms are painful" |
| Add cover letters | "Write cover letters for the top 3 before submitting" |
| Change strategy | "Actually, let's switch to aggressive tailoring for all of them" |

---

## 7. Warm Intro Setup

Warm intro ranking is optional, but it makes `/find-jobs` much more useful. The agent can prioritize a slightly lower-fit job if you have a strong path into the company.

### Recommended Data

| File | Purpose |
|------|---------|
| `data/network/linkedin_connections.csv` | Your exported 1st-degree LinkedIn connections |
| `data/contacts.json` | Known recruiters, hiring managers, referrals, or Apollo/PDL exports |
| `data/hiring_signals.json` | Public hiring posts, repost notes, and company hiring signals |

### What The Agent Does

- Matches target companies against your local connection export
- Prefers contacts in relevant engineering, product, data, recruiting, or leadership roles
- Identifies likely referral paths and drafts a manual ask
- Labels weak matches instead of pretending they are strong referrals

### What The Agent Does Not Do

- It does not log into LinkedIn to search people or posts
- It does not scrape LinkedIn profiles
- It does not send messages automatically
- It does not create or recommend fake accounts

## 8. Tracking Results

### Automatic Tracking

Every search, tailored resume, and application is automatically saved:

| File | What's Tracked |
|------|---------------|
| `data/jobs.json` | All discovered jobs with scores |
| `data/resumes.json` | All resume versions (base + tailored) |
| `data/applications.json` | All applications with status |
| `data/search_strategy.json` | Your targeting preferences |
| `data/metrics/outcomes.json` | Interview/offer/rejection outcomes |

### Manual Updates

When you hear back from a company, update the outcome:

```
/update-outcome
```

Tell the agent what happened. It will:
- Update your application status
- Compute your callback rate
- Track which resume strategies work best
- Give you recommendations

### Reading Your Dashboard

```
/job-status
```

Shows:
```
Application Summary
Total: 24 | Submitted: 18 | Interview: 5 | Offer: 1 | Rejected: 4 | Ghosted: 8

Outcome Metrics:
- Callback rate: 28% (5 interviews / 18 submissions)
- Avg days to response: 6 days
- Best strategy: aggressive (35% callback vs 15% conservative)
- Best submission path: Greenhouse/Lever package or API-assisted flow (based on tracked outcomes)

Recommendations:
- 3 apps sent 7+ days ago with no response — consider follow-up
- Aggressive tailoring outperforms conservative by 2.3x
- Cover letter apps have 40% higher callback — write more
```

---

## 9. Tips & Best Practices

### Resume Tailoring

- **Don't just keyword-stuff.** The agent rewrites bullets to naturally incorporate JD keywords while preserving your real experience.
- **Option B (aggressive) usually scores higher**, but review it carefully. Make sure it still sounds like you.
- **Never fabricate.** The agent preserves all company names, titles, dates, and degrees. If you catch it inventing something, say "That's not accurate, I didn't do X."
- **Provide context the agent doesn't have.** "I actually led the cost optimization project even though my title was IC — emphasize that."

### Job Searching

- **Start broad, then narrow.** First search with defaults, see what comes back, then add filters.
- **Use `excluded_companies` in candidate.yaml** for companies you never want to see.
- **Run /find-jobs weekly** — new jobs appear constantly. The agent skips jobs you've already seen.

### Applying

- **Greenhouse and Lever jobs are usually easiest** — API submission may work, and if it does not, the package is still easy to submit manually.
- **LinkedIn Easy Apply works** but can trigger CAPTCHAs. If you see one, solve it in the browser window and tell the agent to continue.
- **Cover letters help.** The data shows 30-40% higher callback rates with custom cover letters. Let the agent write them.
- **Don't mass-apply.** Stay under 15/day. Quality over quantity.

### Tracking

- **Update outcomes promptly.** The more data the agent has, the better its recommendations get.
- **Review the strategy breakdown weekly.** If conservative tailoring has 0% callbacks, switch to aggressive.
- **Follow up on ghosted applications** after 7-10 days. The agent can draft follow-up emails.

---

## 10. Troubleshooting

| Problem | Solution |
|---------|----------|
| `/find-jobs` returns no results | Try broader search terms, add more sites, increase `hours_old` to 168 |
| MCP server not connecting | Run `/mcp` in Claude Code to check server status |
| Playwright won't open browser | Run `npx playwright install chromium` |
| CAPTCHA on LinkedIn/Indeed | Solve it manually in the browser window, then say "continue" |
| DOCX generation looks bad | Try: "Generate the resume as a simple formatted DOCX with standard fonts" |
| Agent doesn't save to JSON | Say: "Save the results to data/jobs.json" — sometimes it needs a reminder |
| Wrong field values in form | Say: "Change the phone to +1-555-1234" before submitting |
| API submission fails (4xx) | The employer may not expose public submission for that posting, the job may be closed, or the URL format changed. Use the manual package or browser method instead. |
| Agent skips a pause point | Say: "Wait — I want to review the JD analysis before you tailor" |
| JSON file corrupted | Reset it: `echo '[]' > data/jobs.json` (or applications.json, etc.) |

### Getting Help

- Check the agent playbook: `CLAUDE.md`
- Check the implementation plan: `docs/implementation-plan.md`
- Run tests: `python -m pytest tests/ -v`
- Reset all data: delete contents of `data/jobs.json`, `data/applications.json`, `data/resumes.json` (replace with `[]`)

---

## Appendix: How It Works Under the Hood

```
You (the operator)
  │
  │  Strategic guidance at 6 pause points
  │
  ▼
Claude Code (the brain)
  │── Reads your profile (candidate.yaml)
  │── Ranks and deduplicates jobs
  │── Tailors resumes (rewrites summary, skills, bullets)
  │── Scores ATS compatibility
  │── Writes cover letters
  │── Tracks applications in JSON files
  │── Learns from outcomes (which strategies get callbacks)
  │
  ├── MCP: jobspy           → Scrapes 5+ job boards
  ├── MCP: api-submitter    → Submits to Greenhouse/Lever APIs
  └── MCP: playwright       → Drives browser for LinkedIn/Indeed/Workday
```

**Total custom code: ~150 lines.** Everything else is Claude's intelligence + MCP ecosystem.

### Platform Support

| Platform | Method | Reliability | Notes |
|----------|--------|-------------|-------|
| Greenhouse | API (no browser) | Very High | Preferred method |
| Lever | API (no browser) | Very High | Preferred method |
| LinkedIn | Browser (Playwright) | Medium | May encounter CAPTCHA |
| Indeed | Browser (Playwright) | Medium | Cloudflare protection |
| Workday | Browser (Playwright) | Medium | Multi-step wizard |

### Data Flow

```
/find-jobs → data/jobs.json
/tailor-resume → data/resumes.json + data/resumes/*.docx
/apply → data/applications.json
/update-outcome → data/metrics/outcomes.json
Strategy inputs → data/search_strategy.json
```

All files are plain JSON/YAML — human-readable, easy to backup, easy to inspect.
