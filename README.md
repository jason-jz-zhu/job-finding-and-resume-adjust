# JobAgent

**Find out why you're not getting interviews. Fix it. Prove it worked.**

Not another resume tool. A career diagnostic system that tells you exactly what's wrong, fixes it with AI + expert guidance, and uses real outcome data to verify the fix worked.

---

## The Problem

You applied to 50 jobs and got 2 callbacks. You don't know why.

Is it your resume keywords? Your career narrative? Your target roles? The companies you're picking? You have no idea — and no tool tells you. They just say "your ATS score is 65, add more keywords." That's treating the symptom, not the disease.

**"The machine auto-rejected your resume for missing keywords" — that's a myth.** Recruiter surveys show 92% of ATS deployments don't auto-reject on formatting or keywords. What actually kills applications is three different things:

1. **Knockout questions** (work authorization, years of experience, location, shift) — universal, and a wrong answer is an instant, unreviewed rejection
2. **The human scan** — hundreds of applicants per opening, seconds per resume, ~2-3% convert to an interview; the wrong story loses here
3. **AI pre-screening** — growing fast: ~19% of hiring managers already use AI to screen candidates out before human review

Keywords still matter — for ranking and search visibility, not auto-rejection. Your resume mostly dies at the human scan, because it tells the wrong story to the wrong audience.

## The Solution

JobAgent is a **career diagnostic system**. Three steps:

**1. Diagnose** — Find out exactly what's wrong
```
/diagnose

Career Diagnostic Report
━━━━━━━━━━━━━━━━━━━━━━━

YOUR CORE PROBLEM: You're telling the wrong story.

Your resume says: "big company infrastructure manager"
But you're applying to: "growth-stage platform builder" roles
These need completely different narratives.

Layer 1 (ATS): Score 62/100 — missing 5 critical keywords
Layer 2 (Recruiter): Only 3 of 12 bullets show quantified impact
Layer 3 (Positioning): Your narrative fits BigTech (78) but not Startups (45)

FIX THESE 3 THINGS → estimated callback rate: 5% → 25-35%
```

**2. Fix** — Targeted treatment, not generic "improvement"
```
Fix 1: Rewrite summary from "manager" to "platform builder who ships"
Fix 2: Add "observability" + "cost optimization" (you have this experience, just not the words)
Fix 3: Create a separate resume for startup category

→ Generate complete Application Package per company:
  tailored_resume.pdf + cover_letter.txt + answers.json + submission_guide.md
```

**3. Verify** — Did the fix actually work?
```
Applied to 15 jobs with new resume → 5 callbacks (33%)
Before diagnosis: 2/50 callbacks (4%)
After diagnosis: 5/15 callbacks (33%) ← 8x improvement

Growth-stage category: 37% callback ← strategy working
BigTech category: 14% callback ← needs adjustment
→ Next iteration: adjust BigTech narrative
```

Default mode is Application Package mode: the agent prepares the materials and you submit them manually. Browser automation is optional and carries platform-account risk.

## Results

| Approach | Callback Rate | Time Per App | Risk |
|----------|:------------:|:------------:|:----:|
| Manual applications | 5-8% | 30-60 min | None |
| Auto-apply bots (LazyApply, etc.) | 2-6% | 1 min | HIGH (bans) |
| Human VA service (Scale.jobs) | 25-47% | 10 min | Low |
| **JobAgent (AI + Expert)** | **Target: 25-60%** | **3 min to submit once package is ready** | **None in package mode; optional browser mode has platform risk** |

Why higher callback rates? Because every application is individually tailored — resume rewritten for the specific JD, cover letter addressing what the company actually cares about, answers crafted for their screening questions.

---

## How It Works

```
You: /full-pipeline

Agent: "What's your goal for this session?"
You:   "Find remote engineering manager roles, skip Amazon"

Agent: [searches 3 job boards, finds 47 jobs, deduplicates, ranks]
Agent: "Found 47 jobs. 18 remote, 12 strong matches. Here's the breakdown..."
You:   "Focus on the growth-stage companies, top 8"

Agent: [for each job, analyzes JD keywords vs your resume]
Agent: "Google SRE emphasizes 'cost optimization' (5x in JD) but your resume doesn't mention it.
        Should I lead with your $2M cost reduction project?"
You:   "Yes, and emphasize the distributed systems work from my last role"

Agent: [generates Option A (conservative) vs Option B (aggressive)]
Agent: "Option A: score 72→78. Option B: score 72→91. Here's the diff..."
You:   "Option B, but keep the summary from A"

Agent: [generates complete Application Package for each job]
Agent: "8 packages ready. 5 via Greenhouse, 2 LinkedIn, 1 Lever."
You:   "Go"

Agent: [you open each link, follow the 3-minute guide, submit]
```

Total time: **~2 hours for 8 expert-tailored applications.** Manually, this would take 4-8 hours.

---

## What Makes This Different

### vs. Auto-Apply Bots (LazyApply, LoopCV, AIHawk)

They spray 1,000 generic applications. You get flagged by ATS, banned by LinkedIn, and end up with a 2-6% callback rate.

We generate 8 individually tailored applications. Each one is customized for the specific JD with the right keywords, the right positioning, and the right narrative. No automation risk because you submit it yourself.

### vs. AI Resume Tools (Teal, ResumeWorded, Rezi)

They optimize keywords. We reframe your career narrative.

There's a difference between "added Kubernetes to your skills list" and "repositioned your infrastructure experience to lead with cost optimization because that's what this specific hiring manager cares about."

### vs. Human VA Services (Scale.jobs)

Scale.jobs uses $4/hr virtual assistants from India. They can fill forms, but they don't know that "fast-paced environment" in a JD means the team is understaffed, or that Google L5 interviewers care about system design tradeoffs, not just correct answers.

Our expert operators are senior hiring managers who have sat on the other side of the interview table.

### vs. Premium Career Services (FindMyProfession, Career Agents)

They charge $2,000-10,000. We deliver comparable quality at $15-25 per application because AI handles 90% of the work. The expert provides the strategic 10% that AI can't: which companies are worth your time, how to position your career story, and who to reach out to.

---

## Features

| Command | What It Does |
|---------|-------------|
| `/diagnose` | Find out why applications are not converting. 3-layer ATS, recruiter, and positioning analysis. |
| `/find-jobs` | Search jobs, deduplicate, rank by opportunity quality, and surface warm intro paths. |
| `/tailor-resume` | JD keyword analysis. Gap identification. Option A vs B. Generate the tailored resume package. |
| `/apply` | Pre-apply briefing, submission guide, and optional API/browser submission with explicit approval. |
| `/ats-score` | Score a resume against a JD and identify keyword/skills gaps. |
| `/assess-readiness` | Score category readiness and produce a focused improvement plan. |
| `/job-status` | Dashboard: applications, callbacks, metrics, strategy effectiveness. |
| `/update-outcome` | Track results. Build outcome data. Improve future strategies. |
| `/debrief` | Capture interview feedback, concerns, and next-round prep. |
| `/daily-briefing` | New job intelligence, follow-up reminders, and strategy flags. |
| `/full-pipeline` | Run everything end-to-end with strategic checkpoints. |
| `/operator-dashboard` | Multi-client management for career service operators. |
| `/onboard-client` | Structured intake for new clients. |

---

## Quick Start

```bash
# Clone
git clone <repo-url>
cd job-finding-and-resume-adjust

# Install
pip install -e ".[dev]"
npx playwright install chromium

# Configure your profile
cp data/clients/.template/candidate.yaml data/config/candidate.yaml
# then edit data/config/candidate.yaml

# Start
claude
```

Then type `/find-jobs` and follow the prompts.

See [User Guide](docs/user-guide.md) for detailed setup and usage instructions.

---

## For Career Experts: The Operator Model

Are you a senior hiring manager, recruiter, or career coach? Use JobAgent to serve your own clients.

**What you bring**: Industry knowledge, hiring manager perspective, professional network.
**What we provide**: AI tools that make you 3x more productive.

```
/operator-dashboard

  CLIENTS (4 active)
  | Client     | Plan     | Apps | Interviews | Callback | Revenue   |
  |-----------|----------|------|------------|----------|-----------|
  | John Smith | Premium  | 24   | 8          | 33%      | $1,200/mo |
  | Sarah Lee  | Standard | 15   | 5          | 33%      | $800/mo   |
  | Mike Chen  | Premium  | 30   | 12         | 40%      | $1,200/mo |
  | Lisa Wang  | Basic    | 8    | 2          | 25%      | $500/mo   |

  Monthly revenue: $3,700 | Effective rate: $63/hr
```

**What operators do that AI can't**:

- Read between the lines of job descriptions ("fast-paced" = understaffed)
- Judge if a company is worth the client's time (insider knowledge)
- Position the client's career narrative (not just keywords — the story)
- Make introductions (30-50% of tech hires are referrals)
- Coach interviews from a hiring manager's perspective
- Negotiate salary with company-specific leverage

**Economics**: 8 clients at $800/mo average = $6,400/mo revenue. Claude Code costs $200/mo. That's $6,200/mo profit working 15-20 hours/week.

See [Business Report](docs/business-report.md) for the full analysis.

---

## Architecture

```
Claude Code (The Brain)
  Ranking, deduplication, resume tailoring, ATS scoring,
  cover letters, interview prep, outcome tracking
  │
  ├── MCP: jobspy         → Scrapes LinkedIn, Indeed, Glassdoor
  ├── MCP: api-submitter  → Submits to Greenhouse/Lever APIs
  ├── MCP: playwright     → Browser automation (optional, higher risk)
  └── Persistence         → JSON files (jobs, applications, outcomes)
```

**Total custom code: ~150 lines.** Everything else is Claude + the MCP ecosystem.

No database. No backend. No frontend (yet). Just Claude Code, markdown skills, and JSON files.

---

## The Data Moat

Every application generates a tracked data point:

```
{company, role, resume_strategy, keywords_emphasized, ats_score}
  → {outcome, days_to_response, interview_type, salary_offered}
```

After 500+ tracked applications, the dataset can answer questions most tools cannot:
- "Do SRE roles respond better when incident management appears in the top resume section?"
- "Does aggressive tailoring outperform conservative tailoring for startups?"
- "Do cover letters improve callbacks for this category, or just add time?"

This data improves everyone's results and gets more valuable over time.

---

## Pricing

| Tier | For | Price | Includes |
|------|-----|-------|---------|
| **Open Source** | DIY users | Free | All tools, self-serve |
| **Application Packages** | Job seekers | $15-25/app | Tailored resume + cover letter + answers + guide |
| **Expert Service** | Job seekers wanting guidance | $500-1,500/mo | 20-40 packages/mo + strategic guidance |
| **Operator Platform** | Career professionals | $99/mo | Multi-client tools + outcome data + marketplace |

---

## Project Status

- Core agent: Built with schema and unit tests passing (33 tests)
- Skills: 13 slash commands documented in `.claude/skills/`
- MCP servers: api-submitter tested; jobspy + playwright configured and pending real end-to-end validation
- Operator dashboard: Skill-based (CLI), web version planned
- Outcome tracking: Schema defined; real outcome collection is the next validation milestone

See [Implementation Plan](docs/implementation-plan.md) for the detailed roadmap.

---

## Contributing

The tools are open source. Contributions welcome:

- New platform adapters (company-specific form handling)
- Improved tailoring strategies
- Company playbook templates
- Bug fixes and test coverage

---

## Links

- [User Guide](docs/user-guide.md) — Setup and usage instructions
- [Business Report](docs/business-report.md) — Market analysis, competitive landscape, financial projections
- [Implementation Plan](docs/implementation-plan.md) — Technical roadmap
