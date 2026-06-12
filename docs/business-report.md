# JobAgent: AI Career Intelligence Platform

## Business Report & Strategic Plan | March 2026

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Market Overview](#2-market-overview)
3. [Competitive Landscape](#3-competitive-landscape)
4. [Our Product: The Application Package](#4-our-product-the-application-package)
5. [The Expert Advantage](#5-the-expert-advantage)
6. [Outcome Data: Our Real Moat](#6-outcome-data-our-real-moat)
7. [Business Model: Consultancy + Open Source](#7-business-model-consultancy--open-source)
8. [The Operator Platform (Shopify for Career Services)](#8-the-operator-platform-shopify-for-career-services)
9. [Growth Ideas & Product Roadmap](#9-growth-ideas--product-roadmap)
10. [Go-to-Market Strategy](#10-go-to-market-strategy)
11. [Financial Projections](#11-financial-projections)
12. [Risks & Mitigations](#12-risks--mitigations)
13. [Appendix](#13-appendix)

---

## 1. Executive Summary

**Problem**: The U.S. job market is in crisis. Only 116,000 jobs were added in 2025 (vs. 1.46M in 2024). Each job posting attracts 244 applications. Job seekers spend 10-20 hours per week on applications with a 2-3% interview rate. The spray-and-pray bot era is dead (Wonsulting shut down bulk-send, LazyApply has 2.1/5 on Trustpilot). The market is shifting to quality-first.

**Solution**: JobAgent is an AI Career Intelligence Platform that combines three things no competitor has together:

1. **AI-powered Application Packages** — For each job, the agent generates a complete ready-to-submit package: tailored resume, cover letter, pre-written answers, and a step-by-step submission guide. The user submits manually in about 3 minutes, avoiding automation risk in the default workflow.
2. **Domain Expert Guidance** — A human expert (senior hiring manager, industry specialist) provides strategic direction at key moments: which roles to target, what to emphasize, when to skip, how to position.
3. **Outcome Data Intelligence** — Every application is tracked from submission to result. Over time, this becomes proprietary data: "what resume strategy gets callbacks at which companies." This is our Bloomberg data.

**Business Model**: Open source the tools (attract users), sell expert services starting at $19 per application. Category bundles from $49. Full search packages from $149. Enable other domain experts to use our platform to serve their own clients (Shopify for career services).

**Key Metrics**:
- AI-tailored resumes: **37% higher interview rate** vs. generic
- Expert + AI: **30-60% target callback range to validate** vs. 2-6% for bots
- Total custom code: **~150 lines** (everything else is Claude + MCP ecosystem)
- Cost per application package: **~$2-4** (Claude API + expert). Sell from **$19/app**. **85%+ gross margin**.

---

## 2. Market Overview

### 2.1 Market Size

| Segment | 2026 Size | CAGR | 2030 Projection |
|---------|-----------|------|-----------------|
| AI Recruitment Market | $752M | 7.4% | $1.1B+ |
| AI-Powered Recruiting Assistants | $2.22B | 30.6% | $6.4B |
| Job Recruitment Software (Total) | $5.06B | 12.9% | $7.58B |
| Online Recruitment Technology | $17.5B | 12.9% | $46B |

### 2.2 Demand Signals

- **244 applications per job opening** (doubled from 2022)
- **11,000 applications per minute** on LinkedIn (up 45% since 2024)
- **60,000+ tech workers laid off** in 2026 so far
- **200M+ professionals** activated #OpenToWork on LinkedIn
- **50.4% of Blind users** report "struggling to find a job"
- Reverse recruiting went from niche to Fortune/CNBC/CBS coverage in 2025-2026

### 2.3 The Quality vs. Volume Shift

| Era | Strategy | Interview Rate | Trend |
|-----|----------|---------------|-------|
| Pre-2024 | Manual applications | 5-8% | Baseline |
| 2024-2025 | Volume bots (spray-and-pray) | 2-6% | **Dead** |
| 2025-2026 | AI-tailored applications | 15-37% improvement | Rising |
| 2026+ | Expert + AI (quality-first) | 25-60%+ | **Our target** |

### 2.4 Employer Counter-Strategies

- **79% of organizations** use AI/automation in ATS systems
- **64%** auto-reject non-matching resumes
- LinkedIn: 23% ban risk for automation, ML behavioral biometrics
- Greenhouse "Real Talent" fraud detection, async video assessments
- Skills-based hiring replacing resume screening

### 2.5 Regulatory Landscape

| Jurisdiction | Law | Requirement | Effective |
|-------------|-----|-------------|-----------|
| Illinois | HB 3773 | AI disclosure; prohibit bias | Jan 2026 |
| California | FEHA Extension | Human oversight required | Oct 2025 |
| Colorado | CO AI Act | Impact assessments | Active |
| NYC | Local Law 144 | Bias audits | Active |

---

## 3. Competitive Landscape

### 3.1 Market Map

```
                    HIGH QUALITY (Tailored)
                              |
      FindMyProfession        | ★ Our sweet spot
      ($2-4.5K/mo)          |  (Expert + AI, $15-25/app)
                              |
                   Scale.jobs |
                   ($199-1099)|
EXPENSIVE ────────────────────┼──────────────── CHEAP
                              |
                              | LazyApply ($99)
                              | LoopCV ($29/mo)
                              | AIHawk (free)
                              |
                        LOW QUALITY (Spray & Pray)
```

### 3.2 Competitor Tiers

**Tier 1: Volume Bots (Failing)**

| Product | Price | Callback | Rating | Problem |
|---------|-------|----------|--------|---------|
| LazyApply | $99-249 | 2-6% | 2.1/5 | On LinkedIn blacklist |
| LoopCV | $29/mo | Low | Mixed | 12K matches → 14 apps |
| Sonara AI | $29/mo | N/A | N/A | Shut down Feb 2024 |

**Tier 2: AI-Assisted (Growing, no auto-apply)**

| Product | Funding | Users | Rating |
|---------|---------|-------|--------|
| Simplify.jobs | $4.35M (YC) | 1M+ | 4.5/5 |
| Teal HQ | ~$13.8M | Large | 4.6/5 |
| JobRight.ai | $7.7M | 8M+ listings | 4.3/5 |

**Tier 3: Human-Powered (Highest callback)**

| Product | Price | Callback | Model |
|---------|-------|----------|-------|
| Scale.jobs | $199-1,099 | 25-47% | India VAs at $4/hr |
| FindMyProfession | $2-4.5K/mo | High | US career experts |
| Career Agents | $5,950 | High | 7-month guarantee |

**Tier 4: Open Source**

| Project | Stars | Stack | Limit |
|---------|-------|-------|-------|
| AIHawk | 29,552 | Selenium + LangChain | LinkedIn only, no stealth |
| jobpilot | 9 | Claude Code + Playwright MCP | Single-user |

### 3.3 Where We Fit: The Gap Nobody Fills

| | Expert Knowledge | AI Tools | Price | Auto-Submit |
|---|---|---|---|---|
| LazyApply | None | Bot | $99 | Yes (detected) |
| Scale.jobs | None ($4/hr VA) | Basic | $199-1,099 | Human fills forms |
| Teal HQ | None | Yes | $13/week | No |
| FindMyProfession | Yes | Limited | $2,000+/mo | Human fills forms |
| **Us** | **Yes** | **Yes (Claude)** | **$15-25/app** | **Application Package** |

Nobody combines expert knowledge + AI tools at an accessible price. That's our gap.

---

## 4. Our Product: Two Tiers + Category System

### 4.1 The Category Insight

Companies hiring for similar roles at similar stages want to see the **same story** on your resume. Google SRE, Datadog Platform, and Stripe Infrastructure all care about distributed systems, reliability, and scale. Writing a unique resume for each wastes time when 80% of the content is identical.

**Solution**: One resume per **company category**. Cover letters are per-company.

| Within a Category (shared) | Per Company (unique) |
|---------------------------|---------------------|
| Resume narrative arc | Cover letter ("why this company") |
| Professional summary | 2-3 bullet tweaks (company tech stack) |
| Skills ordering + emphasis | Submission guide (Greenhouse vs LinkedIn) |
| Keyword strategy | Screening answers |
| Career positioning | Company intelligence |

**8 Natural Categories** (for engineering leadership):

| Cat | Name | Example Companies | Key Positioning |
|-----|------|-------------------|-----------------|
| A | BigTech Infrastructure IC | Google SRE, Meta Prod Eng, Amazon Systems | Planet-scale reliability expert |
| B | BigTech Engineering Leadership | Google EM, Meta EM, Amazon SDM | Org builder inside large companies |
| C | Growth-Stage SaaS Infrastructure | Datadog, Stripe, Cloudflare, HashiCorp | Platform builder who ships in ambiguity |
| D | Growth-Stage Product Leadership | Notion, Figma, Ramp, Brex | Ships user-facing product fast |
| E | Fintech / Regulated Industry | Stripe, Robinhood, Goldman, JPMorgan | Trustworthy systems where failure costs money |
| F | Data / ML / AI Platform | Databricks, Snowflake, Scale AI, OpenAI | Infrastructure that makes ML possible |
| G | Startup / Early-Stage | Any Series A-B startup | Hands-on builder, wears many hats |
| H | VP / Executive Level | Any VP Eng / CTO hire | Connects engineering to business outcomes |

A typical job seeker targets **2-4 categories**. This cuts resume cost by ~60% and expert time by ~75% vs per-company resumes.

### 4.2 Tier 1: "Position Finder" (AI + Light Expert Review)

For people who know what they want. AI does the heavy lifting. Expert provides direction and quick review. One-time delivery, no ongoing program.

**"We prepare the ammo. You fight the battle."**

**What's included:**

| Component | Detail |
|-----------|--------|
| Job Discovery | AI search across 5+ boards, dedup, rank, category grouping |
| Readiness Score | Lite (AI) + expert quick review and directional advice |
| Category Resume | AI-tailored per category + **expert reviews and gives adjustment notes** |
| Cover Letters | Per-company, AI-generated + **expert spot-checks top 3** |
| Screening Answers | Pre-written answers to common questions |
| Submission Guide | Step-by-step per company ATS |
| Expert Time | **1-2 hours total**: direction on categories, resume quick review, top cover letter check |

**File structure:**
```
categories/growth-saas-infrastructure/
├── category_resume.pdf              ← ONE resume for this entire category
├── category_resume.docx
└── companies/
    ├── datadog/
    │   ├── cover_letter.txt         ← Datadog-specific
    │   ├── answers.json
    │   └── submission_guide.md
    ├── stripe/
    │   └── ...
    └── cloudflare/
        └── ...
```

**Pricing:**

| Product | Price | Includes |
|---------|-------|---------|
| Single Application (trial) | $19 | 1 category resume + 1 cover letter + answers + guide |
| Category Bundle | $49 | 1 category resume + 5 cover letters + expert quick review |
| Search + 2 Categories | $149 | Job search + 2 resumes + 10 cover letters + expert review |
| Search + 3 Categories | $199 | Job search + 3 resumes + 15 cover letters + expert review |
| Extra Cover Letter | $9 | 1 additional company cover letter |

### 4.3 Tier 2: "Career Readiness Program" (Full Expert Coaching + Guarantee)

For people who need strategic transformation. Expert coaches the entire 8-week journey. Structured milestones. Money-back guarantee.

**"We are your coach. From diagnosis to offer, we fight the battle with you."**

**Everything in Tier 1, PLUS:**

| Component | Detail |
|-----------|--------|
| Full Readiness Assessment | Expert deep-reviewed per-category scores + written narrative |
| 10-Item Improvement Checklist | Personalized, prioritized, with detailed next steps per item |
| Expert Resume Positioning | Deep narrative reframing (not keywords — your career story) |
| Expert Strategic Guidance | Category selection, company intel, application priority, weekly adjustments |
| 5 STAR Stories | Written + polished for behavioral interviews |
| 2 Mock Interviews | Expert plays hiring manager for target category |
| Salary Research | Market data per company + negotiation playbook + equity analysis |
| 30+ Applications Tracked | Managed tracking with weekly status reports |
| Follow-up Templates | 1-week, 2-week, 3-week follow-up emails |
| Expert Time | **8-12 hours over 8 weeks** (vs 1-2 hours in Tier 1) |
| **Guarantee** | **3 interviews in 60 days or full refund** |

**The 8-Week Program Structure:**

```
Week 1: Assessment + Foundation
  - Full Readiness Score (per category, expert-reviewed)
  - Expert narrative: "Your score is 52. Here's exactly why and what to fix."
  - 10-item checklist created, prioritized by impact
  - Begin items 1-3 (resume rewrite + ATS optimization)

Week 2: Materials Preparation
  - Category resumes finalized (expert positioned + reviewed)
  - 10+ cover letters generated (expert reviews top picks)
  - STAR stories drafted (5 stories covering key behavioral themes)
  - Checklist items 4-6

Week 3: Interview Readiness
  - Mock interview #1 (expert plays hiring manager, gives feedback)
  - STAR stories polished based on mock feedback
  - Salary research completed (market bands + negotiation script)
  - Checklist items 7-10

Week 4-6: Application Sprint
  - 25+ applications submitted and tracked
  - Weekly status reports: pending, callbacks, rejections, strategy adjustments
  - Expert adjusts strategy based on real callback data
  - Follow-up emails sent for non-responsive applications

Week 7-8: Results + Optimization
  - Outcome analysis: which strategies working, which not
  - Mock interview #2 (if callbacks received)
  - Negotiation coaching (if offers coming)
  - Guarantee check: 3 interviews achieved?
  - Final report: what worked, what to continue, career roadmap
```

**Price: $699** (one-time, 8-week program)

**Upgrade path**: Full Tier 1 credit toward Tier 2. Paid $149 for Tier 1? Upgrade costs $550.

### 4.4 The Readiness Score

**Per-category, not per-person.** "You are 81% ready for Growth SaaS roles but only 55% for FAANG" is actionable. A single global score is not.

| Score Range | Meaning | Action |
|-------------|---------|--------|
| 85-100 | Strong fit | Apply confidently. Minor tweaks. |
| 70-84 | Good fit with gaps | Resume tailoring + targeted prep |
| 55-69 | Moderate fit | Significant positioning work needed |
| Below 55 | Weak fit | Consider different category or longer-term plan |

**Lite Score (Tier 1)**: Automated — keyword match, experience alignment, skills coverage. Free version scores 1 category.

**Full Score (Tier 2)**: Expert-reviewed — adds narrative strength + market competitiveness. Expert writes actionable notes: "Your resume reads like a big-company manager. Needs to read like a platform builder."

### 4.5 The Guarantee (Tier 2 Only)

**"Complete the program, reach 80+ score, submit 25+ applications → get 3 interviews in 60 days, or full refund."**

**Why this is financially safe:**

| Refund Rate | Revenue (20 clients) | After Refunds | Still Profitable? |
|-------------|---------------------|--------------|-------------------|
| 5% (expected) | $13,980 | $13,281 | Yes (95%) |
| 12% | $13,980 | $12,141 | Yes (87%) |
| 25% (bad market) | $13,980 | $10,485 | Yes (75%) |
| 40% (disaster) | $13,980 | $8,388 | Yes (60%) |

**Why refund rate stays low**: To qualify, you must complete 7/10 checklist items + submit 25+ applications. Someone who does 20-30 hours of focused prep with AI-optimized materials almost certainly gets 3+ interviews. Gaming the system requires more effort than succeeding.

### 4.6 Conversion Funnel

```
Free Lite Score (upload resume + 1 JD, get score + gaps)
  → "You're at 58%. Want to improve?"
    → Tier 1: Position Finder ($49-199, self-serve AI packages)
      → After 2-4 weeks of DIY, low callbacks...
        → "Tier 2 clients average 81% score and 3x more callbacks"
          → Tier 2: Career Readiness Program ($699, full credit from Tier 1)
```

### 4.7 Full Feature Set

| Feature | Command | Tier 1 | Tier 2 |
|---------|---------|--------|--------|
| Job Search | `/find-jobs` | AI + expert direction | AI + expert curation |
| Readiness Score | `/assess-readiness` | Lite (AI + expert quick review) | Full (expert deep review + narrative) |
| Resume Tailoring | `/tailor-resume` | AI + expert review notes | Expert deep positioning + rewrite |
| Application Package | `/tailor-resume` + `/apply` | AI + expert spot-check | Expert-reviewed every piece |
| Improvement Checklist | Planned workflow | No | Yes (10 items with detailed next steps) |
| Mock Interview | Planned workflow | No | 2 sessions (expert as HM) |
| Submission Support | `/apply` | Self-serve package/API/browser flow | Managed package/API/browser flow |
| Status Tracking | `/job-status` | Self-serve | Weekly reports + strategy adjustments |
| Outcome Update | `/update-outcome` | Self-serve | Expert analysis + course correction |
| Full Pipeline | `/full-pipeline` | AI + light expert | Expert-guided 8-week program |
| Operator Dashboard | `/operator-dashboard` | N/A | Multi-client management |
| Expert Time | | 1-2 hours (one-time) | 8-12 hours (8 weeks) |
| Guarantee | | No | 3 interviews/60 days or refund |

---

## 5. The Expert Advantage

### 5.1 What an Expert Does That AI Can't

A senior engineering manager (our founder, 13 years experience) knows things that no AI model has. Here are the 6 irreplaceable capabilities with concrete examples:

#### Capability 1: Reading Between the Lines of JDs

AI reads the text of a JD. An expert reads what the JD actually means:

| JD Says | Expert Knows |
|---------|-------------|
| "5+ years experience" | 3 years with big-company experience is fine |
| "distributed systems" | Interview will deep-dive CAP theorem and consistency models |
| "leadership experience" | They want to hear "how you handled an underperformer" |
| "fast-paced environment" | Code for "we're understaffed, you'll do 2 people's work" |
| "collaborative team player" | They had a toxic IC they just fired — they're screening for culture |
| "competitive compensation" | They won't reveal salary band — prepare to anchor first |

#### Capability 2: Company Intelligence

An expert can tell clients things no AI or VA knows:

- "This company just laid off 200 people. This opening is backfill — less competition."
- "Their interview process is 6 rounds over 8 weeks. Unless you really want this, it's not worth the time."
- "This team's manager likes candidates with strong opinions. Don't be diplomatic in the behavioral round."
- "The base salary looks high but their RSU vesting schedule is 4-year cliff. Ask about refresh grants."
- "This 'Staff Engineer' title is actually Senior-level scope. Don't be fooled by the title."
- "They're losing engineers to [competitor] — you have negotiation leverage."

#### Capability 3: Career Positioning (The Most Valuable Skill)

A candidate has these experiences:
- 3 years Google backend engineer
- 4 years startup CTO
- 2 years big company Engineering Manager
- Currently laid off

**What AI does**: Aligns keywords from each experience to the JD.

**What the expert does**: Crafts a narrative strategy:
- "You're targeting Director level. Don't list what code you wrote. Lead with org-building."
- "The startup CTO experience is your biggest asset AND biggest risk. Big companies fear 'too entrepreneurial'. Frame it as: 'Built and scaled a 20-person engineering org that shipped 3 product lines' — not 'I was CTO of a startup'."
- "Google is 3 years ago — put it last. But prepare for the interview question 'Why did you leave Google?'"
- "For this specific company (conservative finance), tone down the move-fast language. Emphasize process, compliance, risk management."

This strategic framing is something AI cannot do. AI treats each experience equally. An expert says "highlight this, downplay that, repackage this third thing entirely."

#### Capability 4: Network & Referrals

30-50% of tech hires come through referrals. Expert can open this channel:

- "I know the VP at this company — let me write you an intro email."
- "My former colleague is on this team. I'll ask about an internal referral."
- "This recruiter and I have worked together. He prefers direct communication — your cover letter should be informal."
- "The company posted on HackerNews last week. Mention it in your interview — shows you follow their work."

No AI tool and no $4/hr VA can do this. A domain expert's network is irreplaceable.

#### Capability 5: Interview Coaching (Hiring Manager Perspective)

Claude can simulate interview questions. An expert provides feedback from the other side of the table:

- "Your answer was 90 seconds too long. Hiring managers zone out after 30 seconds. Start with the punchline."
- "You said 'we built the system'. The interviewer wants to hear what YOU did. Use 'I', not 'we'."
- "For this system design question, your direction is right, but you skipped capacity estimation. At Google, that's an instant downgrade."
- "Your behavioral answer needs a conflict resolution example. Add one about disagreeing with a PM and how you resolved it."
- "You're underselling yourself. When they ask 'What's your biggest achievement?', don't say 'I contributed to the project.' Say 'I led the initiative that saved $2M annually.'"

This feedback comes from having interviewed hundreds of candidates. Claude gives generic advice. The expert gives advice calibrated to the specific company's interview culture.

#### Capability 6: Salary Negotiation Coaching

- "This offer is $260K base. Based on my knowledge of this company's bands, the ceiling for this level is $290K."
- "You have the Stripe interview next week. Use it as leverage: 'I'm in late stages with another company in the payments space.'"
- "Don't give a number first. Say: 'I'm looking for compensation competitive with the market for this level.'"
- "If base is stuck at $260K, pivot: ask for a $40K sign-on bonus. They almost always have budget for that."
- "Their RSU refresh is annual. Negotiate for an accelerated first-year refresh — it's non-standard but they'll do it for strong candidates."

#### Summary: AI vs VA vs Expert

| Capability | AI | $4/hr VA | Expert |
|-----------|-----|---------|--------|
| Read JD subtext | Cannot | Cannot | Can |
| Company intelligence | Cannot | Cannot | Can |
| Career positioning | Surface-level | Cannot | Deep strategic |
| Network/referrals | Cannot | Cannot | Can |
| HM-perspective mock interview | Generic | Cannot | Calibrated |
| Salary negotiation | Generic advice | Cannot | Company-specific |

### 5.2 Where Expert Input Happens in the Workflow

The agent does 90% of the work autonomously. The expert intervenes at 6 strategic moments:

| Moment | Agent Does | Expert Adds |
|--------|-----------|-------------|
| **Before search** | Shows search params, sites, filters | "Skip Amazon — bad culture. Add 'VP Engineering'. Only remote." |
| **After search** | Shows 47 jobs grouped by type | "Focus on the 8 growth-stage companies. This person isn't ready for FAANG." |
| **Before tailoring** | Shows JD keyword analysis + gaps | "Emphasize distributed systems from role X. De-emphasize legacy work." |
| **After tailoring** | Shows Option A vs B with scores | "Option B, but soften the summary — this is a conservative finance company." |
| **Before applying** | Shows pre-apply briefing | "Write a cover letter about cost optimization. Also, let me intro you to the hiring manager." |
| **After results** | Shows callback rate + metrics | "Aggressive strategy works for startups but not enterprise. Switch approach." |

### 5.3 Expert Scalability

| Mode | Clients | Expert Time/Client | Revenue |
|------|---------|-------------------|---------|
| **Deep (Phase 1)** | 5-8 | 3-4 hrs/week | $500-1,500/mo/client |
| **Standard (Phase 2)** | 10-15 | 1-2 hrs/week | $300-500/mo/client |
| **Light (Phase 3)** | 20-30 | 30 min/week | $100-200/mo/client + per-app fees |
| **Playbook only** | Unlimited | 0 (pre-recorded) | $49 one-time (digital product) |

AI handles the volume. Expert provides the strategic edge.

---

## 6. Outcome Data: Our Real Moat

### 6.1 What We Track

Every application generates a data point:

```json
{
  "company": "Google",
  "title": "Senior SRE",
  "platform": "greenhouse",
  "resume_strategy": "aggressive",
  "keywords_emphasized": ["distributed systems", "cost optimization", "Kubernetes"],
  "cover_letter": true,
  "expert_guidance": "Led with infrastructure scaling narrative",
  "ats_score": 88,
  "outcome": "interview",
  "days_to_response": 5,
  "interview_type": "phone screen",
  "final_result": "offer",
  "salary_offered": 285000,
  "notes": "Hiring manager mentioned the cost optimization bullet caught their attention"
}
```

### 6.2 What This Data Enables (After 500+ Applications)

| Insight | Example | Value |
|---------|---------|-------|
| **Company-specific strategy** | "Google SRE rejects 90% of resumes without 'incident management' in top 3 bullets" | Dramatically improves callback rate |
| **Keyword effectiveness** | "'Cost optimization' is the #1 keyword that drives callbacks for engineering manager roles" | Informs tailoring strategy |
| **Submission path effectiveness** | "Greenhouse/Lever package or API-assisted flow gets more callbacks than LinkedIn Easy Apply" | Informs where to apply |
| **Strategy effectiveness** | "Aggressive tailoring: 45% callback. Conservative: 15%. For startups only — enterprise is reversed." | Data-driven strategy |
| **Timing patterns** | "Applications submitted Monday-Wednesday get 2x faster responses than Thursday-Friday" | Informs timing |
| **Salary intelligence** | "Candidates who list $250K get offers. $300K gets ghosted for this role level." | Informs expectations |

### 6.3 How We Collect Outcome Data

**Incentive loop**:
```
User gets application package ($15-25)
  → Applies using the package
    → 5 days later, automated check-in: "Any callbacks?"
      → User reports outcome
        → Gets 1 FREE application credit as reward
          → More data collected
            → Better strategies for everyone
```

**Data grows with usage**: 50 apps → basic patterns. 500 apps → company-specific insights. 5,000 apps → statistically significant "what works" database. This is the moat no competitor can replicate because nobody else tracks the full loop from AI-generated resume to real-world outcome.

### 6.4 Why This Is Our Bloomberg Data

Bloomberg's moat isn't the terminal software — it's the data network. Our moat isn't the Claude skills — it's the outcome data.

| Bloomberg | Us |
|-----------|-----|
| Real-time pricing data | Real-time "what resume strategy works" data |
| Exclusive to Bloomberg terminals | Exclusive to our platform |
| Gets more valuable with more users | Gets more accurate with more applications |
| Took years to build | Takes 6-12 months to reach critical mass |

---

## 7. Business Model: Consultancy + Open Source

### 7.1 The WordPress Model

WordPress is free. Automattic (the company behind it) is worth $7.5B. Red Hat gave away Linux and sold for $34B. The code is not the product.

### 7.1a Complete Product Line — Services × Features

| Product | Type | Price | What User Gets | App Features Used |
|---------|------|-------|---------------|-------------------|
| **Free Score** | Free | $0 | ATS score for 1 resume + 1 JD. Top 3 gaps. | `/ats-score` |
| **Daily Intelligence** | Monthly sub | $19/mo | Daily briefing: new jobs, layoff/hiring alerts, referral opportunities, follow-up reminders, market trends | `/daily-briefing`, RSS/API feeds, outcome data analytics |
| **Tier 1: Position Finder** | One-time | $19-199 | Category resume(s) + cover letters + screening answers + submission guides + lite readiness score + expert quick review | `/find-jobs`, `/tailor-resume`, `/apply`, `/assess-readiness` (lite), `/ats-score` |
| **Tier 2: Career Readiness** | One-time | $699 | Everything in Tier 1 + full expert assessment + 10-item checklist + STAR stories + mock interviews + salary research + 30+ tracked apps + weekly reports + guarantee | All Tier 1 features + planned checklist and mock-interview workflows, `/update-outcome`, `/job-status` (managed), expert prompt system |
| **Operator Platform** | Monthly sub | $99/mo | Multi-client management + outcome data insights + marketplace listing + billing tools | `/operator-dashboard`, `/onboard-client`, batch operations, revenue tracking |

### 7.1b How We Collect Outcome Data (When Client Self-Submits)

Clients use our packages to apply, but they submit themselves. We collect results through:

| Method | How | Expected Response Rate |
|--------|-----|----------------------|
| **5-day auto check-in** | "You applied to Google 5 days ago. Any callbacks?" | Passive reminder |
| **Credit incentive** | Report outcome → get 1 free cover letter credit | 70%+ report rate |
| **Weekly digest** | "You have 5 pending apps this week. Updates?" | Batch collection |
| **Tier 2 managed** | Expert tracks all outcomes directly with client | 100% report rate |
| **`/update-outcome`** | One command: "Google got back, phone screen Tuesday" | Low friction |

We don't need 100% reporting. 50%+ gives enough data for meaningful analytics.

### 7.1c Expert Prompt System

The app prompts the expert only when human judgment is needed. AI handles 95%, expert handles the critical 5%:

| AI Detects | Prompts Expert With |
|-----------|-------------------|
| New 90%+ match job at target company | "Worth prioritizing? Custom cover letter?" |
| Company in target list just had layoffs | "Remove from list, keep (backfill opportunity), or wait 3 months?" |
| Client's ex-colleague joined target company | "Write intro email? Do you know this person?" |
| Application pending 7+ days | "Follow up? What's this company's typical response time?" |
| Callback rate below 20% after 15 apps | "Strategy adjustment needed? Switch category? Change keywords?" |
| Client received interview invitation | "What's this company's interview style? Add mock session?" |
| Client received offer | "Package fair? What to negotiate? What can this company flex on?" |

Expert responds in 30 seconds - 2 minutes per prompt. 5-10 prompts per day across all clients.

**Free tools = marketing funnel. Daily Intelligence = retention layer. Tier 1 = entry product. Tier 2 = the real business.**

### 7.2 Conversion Funnel

```
GitHub / Reddit / HN discovery
  → Free ATS Score (upload resume + 1 JD, get score)
    → "You're at 58%. Want daily job alerts?"
      → Daily Intelligence ($19/mo, ongoing value)
        → See a great opportunity → Tier 1 ($49-199, category packages)
          → Need expert help → Tier 2 ($699, 8-week program)
            → Got the job → keep Daily Intelligence (career monitoring)
              → 1 year later, ready to move → already on platform
          → Monthly expert service ($500-1,500/mo)
            → Some power users become Operators
              → They serve their own clients using our platform
```

### 7.3 Three Revenue Streams

**Stream 1: Per-Application Packages** (self-serve + AI)
- $15-25 per tailored package
- Sold in credit packs: 10 for $150, 30 for $400
- Gross margin: ~90%+ (Claude API cost ~$1-2 per package)
- Target: 200+ customers/month by Month 6

**Stream 2: Expert Services** (consultancy)
- $500-1,500/month per client
- Includes: strategy, guidance at key moments, 20-40 packages/month
- Founder is the first operator. Recruit 3-5 more by Month 6
- Gross margin: ~95%

**Stream 3: Operator Platform** (Shopify model)
- $99/month platform fee + 15% take rate on operator revenue
- Each operator serves 5-15 clients
- Target: 20+ operators by Month 12
- Gross margin: ~80%

### 7.4 Pricing Comparison

| Service | Price | Callback Rate | Cost Per Interview |
|---------|-------|--------------|-------------------|
| LazyApply | $0.10-0.30/app | 2-6% | $2-15 |
| Scale.jobs | $0.40-1.10/app | 25-47% | $0.85-4.40 |
| **Tier 1 (AI self-serve)** | **$19-199 (from $19/app)** | **20-30%** | **~$10-100** |
| **Tier 2 (Expert + Guarantee)** | **$699 program** | **Target: 30-60%** | **~$35-70** |
| FindMyProfession | $2,000-4,500/mo | 30-50% | $200-667 |

Tier 1 is accessible entry. Tier 2 delivers expert quality at 1/3 the price of FindMyProfession — with a guarantee they don't offer.

### 7.5 Tier 2 Unit Economics

At $699 with 8-12 hours of expert time:
- AI cost (resumes, cover letters, STAR stories, interview prep): ~$25-30
- Expert time: 8-12 hours over 8 weeks
- Phase 1 (founder time = "free"): ~$30 cost → $669 profit (96% margin)
- Phase 2 (paid operators at $75/hr): ~$630-930 cost → thin margins
- Solution: As tooling improves, expert time drops from 12 to 6 hours → $450 + $30 = $480 cost → $219 profit (31% margin)
- At scale: raise price to $899 for premium service OR reduce expert time through better templates and automation

---

## 8. The Operator Platform (Shopify for Career Services)

### 8.1 What It Is

An Operator is a domain expert who uses our AI tools to serve job-seeking clients in their field. They bring expertise. We provide the AI infrastructure.

```
Platform (Us)
  │── Provides: AI tools + outcome data + client marketplace + billing
  │── Charges: $99/mo + 15% of operator revenue
  │
  ├── Operator: Senior EM (founder)
  │   └── Serves: engineering managers, directors
  │
  ├── Operator: Finance VP (recruited)
  │   └── Serves: finance professionals, quant analysts
  │
  ├── Operator: Product Director (recruited)
  │   └── Serves: product managers, TPMs
  │
  └── Operator: Healthcare Recruiter (recruited)
      └── Serves: doctors, nurses, hospital admins
```

### 8.2 What Operators Get (Their "Shopify Store")

**Client Management**:
- Multi-client profiles (switch between candidates)
- Batch job search (search once for 5 similar clients)
- Pipeline view: which clients are at which stage

**AI Productivity Tools**:
- All agent skills (/find-jobs, /tailor-resume, /apply, /update-outcome, etc.)
- Application Package generation (3x faster than manual)
- Cover letter + answer generation

**Outcome Data Access**:
- "What strategy works at Company X" (from aggregate platform data)
- Per-client callback metrics
- Strategy effectiveness breakdown

**Business Tools**:
- Client communication (automated status updates)
- Revenue tracking (hours per client, effective hourly rate)
- Stripe billing integration

**Marketplace Listing**:
- Profile page with bio, expertise, pricing, reviews
- Client matching (job seekers find operators by industry/level)
- Verified callback rate badge

### 8.3 Why Operators Stay

| Retention Mechanism | How It Works |
|-------------------|-------------|
| **Client marketplace** | Leaving = losing your source of new clients |
| **Outcome data** | Only available on platform. "Google responds to X strategy" |
| **Productivity tools** | Without AI tools, back to manual (3x slower) |
| **Brand & trust** | "Certified JobAgent Operator" badge carries weight |
| **Playbook ecosystem** | Your published playbooks generate passive revenue on our platform |

### 8.4 Operator Economics

```
Revenue: 8 clients × $800/mo average               = $6,400/mo
Cost:    Platform fee                               = $99/mo
         Platform take rate (15%)                   = $960/mo
         Claude Code (operator's subscription)      = $200/mo
         Time: 15-20 hrs/week                       = $0 (their labor)
Net:                                                = $5,141/mo
Effective hourly rate:                              = $64-86/hr
```

At premium pricing ($1,500/client), effective rate reaches $100-150/hr. This is compelling for career coaches and recruiters who currently make $50-80/hr.

---

## 9. Growth Ideas & Product Roadmap

### 9.1 Top 10 Growth Ideas (Ranked)

| Rank | Idea | Impact | Feasibility | Phase |
|------|------|--------|------------|-------|
| 1 | **Application Package Mode** | Very High | Very High | Now |
| 2 | **Per-Application Pricing ($15-25)** | Very High | High | Month 1 |
| 3 | **Outcome Data Moat** | Very High | Medium | Month 1 (starts accumulating) |
| 4 | **Operator Dashboard** | High | Medium | Month 6 |
| 5 | **Tiered Model Architecture** | Medium-High | High | Month 3 |
| 6 | **Mock Interview Module** | High | High | Month 2 |
| 7 | **Free ATS Score Tool (viral growth)** | Medium-High | High | Month 2 |
| 8 | **Company Playbooks** | Medium | High | Month 4 |
| 9 | **Career Lifecycle Product** | Medium | Medium | Month 12 |
| 10 | **Job Market Intelligence API** | Medium (long-term) | Medium | Month 18 |

### 9.2 Idea Details

**1. Application Package Mode** (See Section 4)
The core innovation. Every application produces a complete, ready-to-submit package. User submits in 3 minutes. Zero automation risk.

**2. Per-Application Pricing**
Charge per package, not per month. Job seekers use the tool intensely for 2-8 weeks then stop. Per-app pricing aligns with that usage pattern. Credit packs: 10 for $150, 30 for $400.

**3. Outcome Data Moat**
Track every application from submission to result. Incentivize outcome reporting with free credits. After 500+ tracked applications, we have data nobody else has: what actually works per company, per role, per strategy. This data is our Bloomberg.

**4. Operator Dashboard**
Web-based dashboard for managing multiple clients. Pipeline view, batch search, communication tools, billing, analytics. This turns us from a tool into a platform. Phase 1 MVP: simple CLI wrapper. Phase 2: web dashboard.

**5. Tiered Model Architecture**
Use Claude (Sonnet/Opus) for high-judgment tasks (tailoring, cover letters). Use cheaper models (DeepSeek $0.28/M tokens, Haiku, or local Ollama) for mechanical tasks (dedup, extraction, formatting). Reduces cost per package from ~$2 to ~$0.50 without quality loss on the parts that matter.

**6. Mock Interview Module**
After submitting an application, the agent shifts to interview prep mode. Claude plays the interviewer, asks role-specific questions, evaluates answers, suggests STAR-framework improvements. This is included in the Application Package as `interview_prep.md` (basic version) and available as a live interactive session ($25/session or included in expert service).

**Revenue impact**: Extends revenue per client from "search phase" into "interview phase." $200-300 additional revenue per client who gets callbacks.

**7. Free ATS Score Tool**
A free, public web tool: paste resume + job description, get instant ATS compatibility score (0-100) with specific improvement suggestions. No login required. This is the "HubSpot Website Grader" play — free tool that markets the paid product.

**Growth mechanic**: User gets score → "Want a higher score? Let us tailor your resume for $15" → conversion to paid.

**8. Company Playbooks**
Operators create and sell digital playbooks for specific companies or industries. "The Google L5 Application Playbook" by a former Google hiring manager. "Breaking Into Quant Finance" by a Goldman VP.

Each playbook includes:
- Optimal resume template for that company
- Common interview questions with model answers
- Insider tips on what the hiring committee values
- Pre-configured agent settings (keywords, strategy, emphasis areas)
- Sold at $49 each — passive revenue for operators

**9. Career Lifecycle Product**
Beyond job search: annual resume refresh, salary benchmarking, promotion readiness assessment, passive job monitoring ("alert me if a perfect-match role appears"). Turns a 2-8 week tool into a lifelong career companion. Subscription: $20-50/month ongoing.

**10. Job Market Intelligence API**
Aggregate job search data into a dashboard or API: which companies are hiring, salary ranges by role/geography, hiring velocity trends. Sell to recruiters, staffing agencies, workforce development orgs. This becomes viable after 12+ months of data accumulation.

### 9.3 Must-Build Features (from Competitive Gap Analysis)

These features were identified by analyzing AIApply and other competitors. They address gaps no competitor fills.

**11. Free ATS Checker as Lead Magnet (Month 1)**

A zero-friction, public-facing web tool:
- Drag-and-drop resume upload + paste JD
- Instant ATS score (0-100) + top 3 gaps + quick fixes
- No login required, no signup wall
- CTA: "Score too low? Let us fix it → $19 trial"

Why: AIApply's free ATS checker is their #1 traffic driver despite their product being mediocre. A better free tool with our diagnostic depth would out-compete them on their own turf. This is the top-of-funnel that feeds everything else.

**12. Chrome Extension — "Score Any Job in 1 Click" (Month 3)**

Browser extension that works on any job listing page (LinkedIn, Indeed, Greenhouse, etc.):
- One click → scores your saved resume against this JD
- Shows: ATS match %, missing keywords, category fit
- "Generate Application Package" button → sends to JobAgent
- Passive distribution through Chrome Web Store

Why: AIApply has ~10K Chrome users. A better extension with our diagnostic+category system would be a strong distribution channel. Users discover us while browsing jobs, not by searching for career tools.

**13. Outcome Benchmarking — "How Do You Compare?" (Month 6+)**

After accumulating 500+ tracked outcomes:
- "Candidates with your profile in Growth SaaS category average 28% callback rate. You're at 35% — above average."
- "Senior EMs targeting BigTech get their first interview in 12 days on average. You're at day 8."
- Company-specific benchmarks: "Google SRE has a 12% callback rate for cold applications, but 45% for referrals."

Why: Nobody has this data. It becomes the moat. AIApply tracks nothing. Teal tracks nothing. We're the only platform that connects resume strategy → application → outcome at scale.

**14. Post-Interview Debrief — "/debrief" (Month 2)**

After a user has an interview:
- User tells the agent what happened: questions asked, how they answered, interviewer reactions
- Agent analyzes: "Based on what you described, the likely concern is X. Here's how to address it in the next round."
- Expert adds: "This company's second round focuses heavily on system design. Prepare for Y specifically."
- Tracks: which interview prep strategies led to offers vs rejections

Why: Every competitor's relationship with the user ends at "application submitted." This extends our relationship through the entire funnel: diagnosis → application → interview → offer → negotiation. More touchpoints = more data = more value = more retention.

**15. Pay-for-Performance Option — "Pay When You Get Interviews" (Month 4, experimental)**

Alternative pricing model for Tier 2:
- Pay $199 upfront (reduced from $699)
- If you get 3+ interviews within 60 days: pay remaining $500
- If you don't: you keep the $199 and owe nothing more
- Total if successful: $699 (same as current Tier 2)
- Total if unsuccessful: $199 (we absorb the loss)

Why: This is the ultimate trust signal. "We only get fully paid if we deliver results." It reverses the risk entirely — the user risks $199, we risk $500 of our time. This would be the strongest conversion tool in the market but needs careful financial modeling.

Risk: If callback rate is genuinely 30%+, then 90%+ of clients pay the full $699. If market conditions are bad, we absorb losses. Test with 20 clients before scaling.

### 9.4 Updated Roadmap with New Features

| Month | Build | Revenue Impact |
|-------|-------|---------------|
| 1 | Free ATS Checker (lead magnet) | Top-of-funnel traffic |
| 1 | Application Package Mode | Core product |
| 1 | `/diagnose` as entry point | Core product |
| 2 | Post-Interview Debrief (`/debrief`) | Extends relationship through full funnel |
| 2 | Mock Interview Module | Tier 2 value add |
| 3 | Chrome Extension | Distribution channel |
| 3 | Tiered Model Architecture | Cost optimization |
| 4 | Pay-for-Performance (experimental) | Conversion accelerator |
| 4 | Company Playbooks | Passive revenue for operators |
| 6 | Operator Dashboard (web) | Platform scale |
| 6+ | Outcome Benchmarking | Moat / data advantage |
| 12 | Career Lifecycle Product | Retention |
| 18 | Job Market Intelligence API | B2B revenue |

---

## 10. Go-to-Market Strategy

### 10.1 How Similar Tools Got Users

**AIHawk (29K stars)**: Reddit post "I applied to 1,000 jobs and got 50 interviews while sleeping" → picked up by Entrepreneur.com, 404 Media, TechCrunch, Business Insider. **Lesson**: Results + numbers = viral.

**Simplify (1M users, YC)**: Founder's first LinkedIn post, then physical cards at Stanford/MIT/Berkeley, then a community job list GitHub repo (44K stars) that drives recurring traffic. **Lesson**: Community resource = organic growth engine.

### 10.2 Our Launch Plan

**Pre-Launch (Week 1-2)**:
- Demo GIF showing full workflow (search → tailor → package → submit in 3 min)
- README with setup instructions
- Discord community server

**Launch Week (coordinated 48-hour blitz)**:
- Tuesday 8-9 AM EST: Show HN post
- Same day: Reddit posts (r/recruitinghell, r/cscareerquestions, r/jobs)
- Same day: Twitter/X thread + LinkedIn personal story
- Goal: GitHub Trending within 24 hours

**Week After**: Product Hunt launch, awesome-list submissions, Dev.to/Medium articles

**Ongoing**: Community job list repo (like Simplify's 44K-star list), weekly results posts, user stories

### 10.3 The Viral Hook

> "Claude Code tailored my resume for 20 jobs. I got 8 interviews. The whole thing took 2 hours."

NOT: "I built a bot that mass-applied to 1000 jobs" (this triggers negative reaction now).

### 10.4 Where Job Seekers Are

| Channel | Size | Best Format |
|---------|------|-------------|
| r/recruitinghell | 591K | Frustration + solution |
| r/cscareerquestions | 1.2M | Technical how-to |
| r/jobs | 3.5M | Results with numbers |
| Blind | 12M+ | Tool recommendations |
| LinkedIn #OpenToWork | 200M+ | Personal story + data |
| Hacker News | Tech-focused | Show HN |
| Discord (Reactiflux) | 200K+ | Direct recommendations |

---

## 11. Financial Projections

### 11.1 Phase 1: Solo Operator (Month 1-3)

```
Revenue:
  Tier 1 (Position Finder): 100 customers × avg $95      = $9,500
  Tier 2 (Career Readiness): 5 clients × $699             = $3,495
  Total                                                    = $13,095/mo

Cost:
  Claude Code                                              = $200
  Refunds (Tier 2, ~10%):                                  = $350
  Total                                                    = $550

Profit:                                                    = $12,545/mo
```

### 11.2 Phase 2: Small Team (Month 3-6)

```
Revenue:
  Tier 1: 350 customers × avg $100                         = $35,000
  Tier 2: 15 clients × $699 (across 3 operators)           = $10,485
  Playbooks: 50 sales × $49                                = $2,450
  Total                                                     = $47,935/mo

Cost:
  Claude/API costs                                          = $2,000
  Refunds (~10% of Tier 2)                                  = $1,050
  Total                                                     = $3,050

Profit:                                                     = $44,885/mo ($539K/yr)
```

### 11.3 Phase 3: Platform (Month 6-12)

```
Revenue:
  Tier 1: 800 customers × avg $110                         = $88,000
  Tier 2: 40 clients × $699 (across 10 operators)          = $27,960
  Operator SaaS: 10 operators × $99                         = $990
  Operator take rate: 15% × $27,960                         = $4,194
  Playbooks: 300 sales × $49                                = $14,700
  Total                                                     = $135,844/mo ($1.63M/yr)

Cost:
  Engineering (2 people)                                    = $15,000
  AI infrastructure                                         = $5,000
  Marketing                                                 = $5,000
  Refunds (~8% of Tier 2)                                   = $2,237
  Total                                                     = $27,237

Profit:                                                     = $108,607/mo ($1.30M/yr)
```

### 11.4 Phase 4: Scale (Month 12-24)

```
Revenue:
  Per-app packages: 2,000 customers                      = $300,000
  200 operators × SaaS + take rate                        = $260,000
  Playbooks + interview prep                              = $50,000
  Total                                                   = $610,000/mo ($7.3M/yr)

Cost:
  Team (8 people)                                         = $80,000
  Infrastructure + AI                                     = $20,000
  Marketing                                               = $30,000
  Total                                                   = $130,000

Profit:                                                   = $480,000/mo ($5.8M/yr)
```

---

## 12. Risks & Mitigations

| Risk | Severity | Mitigation |
|------|----------|-----------|
| **LinkedIn bans** (23% risk for automation) | High | Application Package mode = zero automation risk. Browser auto-apply is optional with stealth. |
| **Greenhouse/Lever API requires employer keys** | Medium | Application Package mode doesn't need API. Browser fallback. |
| **Tools get copied** | High probability, Low impact | Open source the tools deliberately. Moat is outcome data + expert network. |
| **Local models match Claude quality** | Medium | Quality gap is real for cover letters and narrative framing. Offer tiered quality. |
| **Operators leave platform** | Medium | Outcome data + client marketplace are the lock-in. |
| **Regulatory changes** | Low-Medium | Human-in-the-loop design already compliant. |
| **Job market improves** | Low impact | Reposition from "desperate need" to "competitive edge." |

### Anti-Detection (for Optional Auto-Apply)

4-layer approach for users who choose browser automation:

| Layer | What | Effect |
|-------|------|--------|
| 1. Persistent browser profile | Real cookies, headed mode | Looks like real user |
| 2. Stealth JS injection | Patch navigator.webdriver, spoof WebGL | Defeats JS detection |
| 3. Human-in-the-loop | Operator approves each step | Irregular timing |
| 4. Session hygiene | Manual login, residential IP, 15/day max | Defeats velocity detection |

Estimated ban risk after mitigations: ~5-8% (vs. 23% baseline).

---

## 13. Appendix

### 13.1 Technical Architecture

```
Claude Code (The Brain)
  │── Ranking, deduplication, resume tailoring, ATS scoring,
  │   cover letters, interview prep, strategic decisions
  │
  ├── MCP: jobspy              → Scrapes jobs from LinkedIn/Indeed/Glassdoor
  ├── MCP: api-submitter       → HTTP POST to Greenhouse/Lever APIs
  ├── MCP: playwright          → Browser automation (optional, with stealth)
  ├── Skills: 9 slash commands (find-jobs, tailor-resume, apply, etc.)
  └── Persistence: JSON files (jobs, applications, resumes, outcomes)
```

Total custom code: **~150 lines** (API submitter only). 33 tests, all passing.

### 13.2 Cost Comparison: AI Models

| Model | Cost/1M tokens | Quality | Best For |
|-------|---------------|---------|----------|
| DeepSeek V3.2 | $0.28 input | 85-90% | Keyword extraction, dedup |
| Gemini Flash-Lite | $0.075 input | 80-85% | Bulk analysis |
| Claude Haiku | $1.00 input | 90% | Fast tailoring |
| Claude Sonnet | $3.00 input | 95%+ | Cover letters, narratives |
| Ollama + Llama 8B | Free | 80-85% | Privacy-conscious users |
| Claude Code Max | $200/mo flat | Best | Operator workstation |

Optimal approach: DeepSeek for mechanical tasks + Claude for writing = ~$5-10/month for 50 apps/day.

### 13.3 Data Sources

- Fortune Business Insights, Business Research Insights, Grand View Research — Market sizing
- LinkedIn Economic Graph — Application volume data
- Scale.jobs, FindMyProfession, Career Agents — Competitor pricing
- Trustpilot, RealReviews.io — Product ratings
- Reddit, Blind, Twitter — User sentiment
- GitHub — Open source project statistics
- State legislature records — IL HB 3773, CA FEHA, CO AI Act, NYC LL 144
- Gartner — Agentic AI market trends

### 13.4 Key Definitions

- **Application Package**: A complete, ready-to-submit bundle (tailored resume, cover letter, pre-written answers, interview prep, submission guide) generated for a specific job
- **MCP**: Model Context Protocol — open standard for connecting AI models to external tools
- **ATS**: Applicant Tracking System — software employers use to filter applications
- **Operator**: A domain expert who uses our AI tools to serve job-seeking clients
- **Outcome Data**: Tracked results of each application (callback, interview, offer, rejection) linked to the strategy used
- **Callback Rate**: Percentage of applications resulting in an interview invitation

---

*Report compiled March 2026. Data reflects market conditions as of Q1 2026.*
*Updated with feasibility analysis, value proposition assessment, and growth ideas.*
