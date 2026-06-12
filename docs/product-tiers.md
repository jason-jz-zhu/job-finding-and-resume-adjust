# Product Tier Structure: Position Finder + Career Readiness Program

## 1. Company Category System

### 1.1 Why Categories, Not Individual Companies

The core insight: companies hiring for similar roles at similar stages want to see the same story on your resume. Google SRE, Datadog Platform Engineer, and Stripe Infrastructure all care about distributed systems, reliability, and scale. Writing a unique resume for each wastes time and money when 80% of the content is identical.

**What varies within a category:**
- Cover letter (company-specific "why us" narrative)
- 2-3 bullet point tweaks (reference company-specific tech stack)
- Submission guide (platform-specific: Greenhouse vs Lever vs LinkedIn)

**What stays the same within a category:**
- Resume narrative arc (the story of who you are)
- Professional summary
- Skills ordering and emphasis
- Bullet point framing and keyword strategy
- Overall positioning (IC vs leader, builder vs optimizer)

### 1.2 The 8 Categories (Engineering Leadership Domain)

These categories are defined by the intersection of THREE dimensions:
- **Company Stage**: FAANG/BigTech, Growth-Stage, Startup/Early
- **Role Type**: IC/Architect, Manager/Director, VP/Executive
- **Industry Vertical**: Infrastructure, Product/Consumer, Data/ML, Fintech

Not every combination is a real category. The following 8 represent the natural clusters where job descriptions actually converge:

---

**Category A: BigTech Infrastructure (IC Track)**
- Example companies: Google SRE, Meta Production Engineering, Amazon Systems, Apple Infrastructure
- Resume narrative: Scale, reliability, distributed systems, cost optimization
- Key keywords: SLO/SLI, incident management, capacity planning, Kubernetes, Terraform
- Positioning: Deep technical IC who operates at planet-scale

**Category B: BigTech Engineering Leadership**
- Example companies: Google EM, Meta EM, Amazon SDM, Microsoft EM
- Resume narrative: Org building, cross-team influence, delivery at scale, performance management
- Key keywords: headcount planning, technical strategy, stakeholder management, OKRs
- Positioning: Proven leader who scales teams inside large orgs with process

**Category C: Growth-Stage SaaS Infrastructure**
- Example companies: Datadog, Stripe, Cloudflare, HashiCorp, Confluent, Elastic
- Resume narrative: Building from 10 to 100, platform reliability, developer experience
- Key keywords: platform engineering, observability, CI/CD, multi-tenant, API design
- Positioning: Builder who can architect AND ship, comfortable with ambiguity

**Category D: Growth-Stage Product Engineering Leadership**
- Example companies: Notion, Figma, Canva, Ramp, Brex, Plaid
- Resume narrative: Product velocity, team autonomy, user obsession, shipping culture
- Key keywords: product engineering, A/B testing, feature velocity, cross-functional
- Positioning: Leader who ships user-facing product fast with high-quality bar

**Category E: Fintech / Regulated Industry**
- Example companies: Stripe, Square, Robinhood, Goldman Sachs, JPMorgan, Bloomberg
- Resume narrative: Reliability in regulated environments, compliance, risk management
- Key keywords: PCI-DSS, SOC2, audit, financial systems, low-latency, data integrity
- Positioning: Engineer/leader who builds trustworthy systems where failure has real consequences

**Category F: Data / ML / AI Platform**
- Example companies: Databricks, Snowflake, Scale AI, OpenAI, Anthropic, dbt Labs
- Resume narrative: Data infrastructure at scale, ML pipelines, platform thinking
- Key keywords: data pipeline, feature store, model serving, Spark, Airflow, dbt
- Positioning: Builder of the infrastructure that makes ML/AI possible

**Category G: Startup / Early-Stage (Series A-B)**
- Example companies: Any pre-Series-C startup in the candidate's target space
- Resume narrative: Zero-to-one building, wearing many hats, speed over perfection
- Key keywords: founding engineer, greenfield, rapid iteration, full-stack, scrappy
- Positioning: Hands-on leader who can build the plane while flying it

**Category H: VP / Executive Level**
- Example companies: Any company hiring VP Eng, CTO, Head of Engineering
- Resume narrative: Business impact, org design, board communication, M&A tech due diligence
- Key keywords: P&L ownership, engineering strategy, talent acquisition, culture building
- Positioning: Executive who connects engineering execution to business outcomes

---

### 1.3 How Many Categories Per Job Seeker

A typical engineering leader targets **2-4 categories**. Examples:

| Candidate Profile | Primary Category | Secondary | Optional |
|-------------------|-----------------|-----------|----------|
| Sr EM at Google wanting to stay BigTech | B (BigTech Leadership) | D (Growth Product) | - |
| Staff Eng wanting IC roles | A (BigTech Infra IC) | C (Growth Infra) | F (Data/ML) |
| EM wanting to move to startups | G (Startup) | C (Growth Infra) | D (Growth Product) |
| Director eyeing VP roles | H (VP/Exec) | B (BigTech Leadership) | D (Growth Product) |
| Data eng wanting Data/ML leadership | F (Data/ML) | C (Growth Infra) | E (Fintech) |

### 1.4 Category Package vs Per-Company Addon

**Category Package (one per category):**

```
packages/{client}/categories/growth-saas-infrastructure/
├── category_resume.pdf              # The ONE resume for this category
├── category_resume.docx             # Editable source
├── category_strategy.json           # Keywords, positioning, narrative notes
├── category_keywords.json           # Top 30 keywords ranked by importance
└── companies/                       # Per-company addons
    ├── datadog-platform-eng/
    │   ├── cover_letter.txt         # Datadog-specific cover letter
    │   ├── answers.json             # Pre-written screening answers
    │   ├── submission_guide.md      # Step-by-step for their ATS
    │   └── company_intel.json       # Company-specific notes
    ├── stripe-infrastructure/
    │   ├── cover_letter.txt
    │   ├── answers.json
    │   ├── submission_guide.md
    │   └── company_intel.json
    └── cloudflare-systems/
        ├── ...
```

**Cost structure with categories:**

| Without Categories | With Categories |
|-------------------|-----------------|
| 20 companies = 20 unique resumes | 20 companies across 3 categories = 3 resumes |
| ~$2 AI cost per resume = $40 | ~$2 per category resume + $0.50 per cover letter = $16 |
| 2 hours expert time per resume = 40 hrs | 2 hours per category + 10 min per company = 9.3 hrs |

Categories cut cost by 60% and expert time by 75% while maintaining the same quality for cover letters and company-specific materials.

### 1.5 Readiness Score Per Category

The Readiness Score makes more sense at the category level than the individual company level because the score measures how well-positioned you are for a TYPE of role, not a specific opening.

**Readiness Score Dimensions (per category):**

| Dimension | Weight | What It Measures |
|-----------|--------|-----------------|
| Resume Keyword Match | 25% | How well your resume covers the top 30 keywords for this category |
| Experience Alignment | 25% | How directly your past roles map to what this category wants |
| Skills Gap | 20% | Missing technical or leadership skills vs category requirements |
| Narrative Strength | 15% | How compelling your positioning story is for this category |
| Market Competitiveness | 15% | Your seniority, comp expectations, and location vs market supply |

**Score Ranges:**
- 85-100: Strong fit. Apply confidently. Minor tweaks only.
- 70-84: Good fit with gaps. Addressable with resume tailoring and prep.
- 55-69: Moderate fit. Significant positioning work needed. May need skill building.
- Below 55: Weak fit. Consider a different category or longer-term development plan.

---

## 2. Package Contents Per Tier

### 2.1 Tier 1: "Position Finder" (Self-Serve + AI)

**Target user:** Job seeker who knows what they want, has a decent resume, and can apply themselves. They need efficiency, not transformation.

**What they get:**

**A. Job Discovery Report**
- AI-powered search across 5+ job boards
- Deduplication and relevance ranking
- Jobs grouped into recommended categories (the system suggests which 2-4 categories fit them)
- 20-50 matched positions with relevance scores

**B. Lite Readiness Score (per category)**
- Automated score based on resume keyword analysis and experience parsing
- No expert review, no narrative assessment
- Shows: "You are 72% ready for Growth-Stage SaaS Infrastructure roles"
- Includes top 5 gaps: "Missing keywords: observability, platform engineering, multi-tenant"

**C. Base Category Package (per category purchased)**
- One tailored resume per category
- AI-generated, no expert review
- Keyword-optimized for the category
- Skills reordered, summary rewritten, bullets adjusted
- ATS score before/after

**D. Per-Company Cover Letter + Submission Materials**
- One cover letter per company (AI-generated)
- Pre-written answers to common screening questions
- Submission guide (which ATS, which fields, step-by-step)

**What they DO NOT get:**
- Expert deep strategic review (8+ hours)
- Full narrative positioning (Tier 2 only)
- Interview preparation
- Mock interviews or STAR stories
- Salary research or negotiation coaching
- Ongoing tracking or follow-up
- Any guarantee

**What they DO get from expert (1-2 hours):** Category direction advice, resume quick review with adjustment notes, spot-check of top 3 cover letters.

**File structure for a Tier 1 customer:**

```
packages/{client}/
├── tier: "position_finder"
├── discovery_report.json            # Job matches + categories
├── readiness_scores.json            # Lite scores per category
├── categories/
│   ├── growth-saas-infrastructure/
│   │   ├── category_resume.pdf
│   │   ├── category_resume.docx
│   │   └── companies/
│   │       ├── datadog/
│   │       │   ├── cover_letter.txt
│   │       │   ├── answers.json
│   │       │   └── submission_guide.md
│   │       └── stripe/
│   │           ├── cover_letter.txt
│   │           ├── answers.json
│   │           └── submission_guide.md
│   └── bigtech-infrastructure-ic/
│       ├── category_resume.pdf
│       ├── category_resume.docx
│       └── companies/
│           └── google-sre/
│               ├── cover_letter.txt
│               ├── answers.json
│               └── submission_guide.md
└── applications.json                # Self-tracking (optional)
```

---

### 2.2 Tier 2: "Career Readiness Program" (Comprehensive + Expert + Guarantee)

**Target user:** Job seeker who needs strategic transformation. Maybe transitioning levels, changing industries, or struggling with callbacks. They need an expert to tell them what they are doing wrong and how to fix it.

**Everything in Tier 1, PLUS:**

**E. Full Readiness Assessment (Expert-Reviewed)**
- All 5 dimensions scored by expert, not just AI
- Expert narrative: "Here is why you are scoring low in this category and exactly what to change"
- Comparison to successful candidates in the same category (from outcome data)
- Honest assessment: "You should NOT apply to this category. Here is why."

**F. 10-Item Improvement Checklist**
A personalized, prioritized list. Not generic advice. Example:

```
Your Readiness Checklist (Growth-Stage SaaS Infrastructure):

1. [HIGH] Rewrite professional summary - currently reads as "big company manager",
   needs to read as "platform builder who ships"
2. [HIGH] Add quantified impact to Bullet 3 of Role X - "reduced latency" is vague,
   needs "$2M/year savings" or "p99 from 800ms to 50ms"
3. [HIGH] Missing keyword: "observability" - you have monitoring experience at Company Y,
   reframe it as observability
4. [MED] Skills section lists 22 skills - cut to 12, lead with: Kubernetes, Terraform,
   distributed systems, platform engineering
5. [MED] Add a "Technical Leadership" section - your IC bullets hide the fact that you
   led 3 platform migrations
6. [MED] Cover letter template needs a "why growth-stage" paragraph - use your startup
   experience as proof
7. [LOW] LinkedIn headline doesn't match resume positioning - update to match
8. [LOW] GitHub has no recent activity - pin 2-3 relevant repos or contributions
9. [LOW] Remove "References available upon request" - wastes space, everybody knows this
10. [LOW] Professional headshot on LinkedIn is 5+ years old - update it
```

**G. Expert Strategic Guidance (Throughout)**
- Category selection: expert tells you which categories to target and which to skip
- Resume narrative: expert rewrites your story, not just keywords
- Company-specific intelligence: "This company just had layoffs, this is backfill, less competition"
- Application priority ordering: "Apply to these 5 first, they respond fastest"
- Weekly check-ins (async or call) to adjust strategy based on results

**H. Interview Preparation Package**
- 5 STAR stories written and polished (Situation, Task, Action, Result)
- Tailored to the categories being targeted
- System design talking points per category
- Behavioral question bank with model answers
- "Why this company" answers for each target company

**I. Mock Interview Sessions**
- 2 mock interviews included (30 min each)
- Expert plays hiring manager for the target category
- Recorded with feedback notes
- Follow-up improvement plan

**J. Salary Research + Negotiation Prep**
- Salary bands for each target company/role (from Levels.fyi, Blind, expert knowledge)
- Negotiation script: "If they offer X, say Y"
- Competing offer leverage strategy
- Equity/RSU valuation guidance

**K. Application Tracking + Follow-Up**
- 30+ applications tracked from submission to outcome
- Weekly status reports: what is pending, what to follow up on
- Follow-up email templates (1-week, 2-week, 3-week after application)
- Outcome analysis: which strategies are working, which to adjust

**L. The Guarantee**
- 3 interviews within 60 days of starting the program, or full refund
- See Section 5 for details

**File structure for a Tier 2 customer:**

```
packages/{client}/
├── tier: "career_readiness"
├── discovery_report.json
├── readiness_assessment/
│   ├── full_scores.json             # Expert-reviewed scores per category
│   ├── expert_narrative.md          # Written assessment
│   ├── checklist.json               # 10-item improvement plan
│   └── category_recommendations.md  # Which categories to target and why
├── categories/
│   ├── growth-saas-infrastructure/
│   │   ├── category_resume.pdf      # Expert-reviewed resume
│   │   ├── category_resume.docx
│   │   ├── category_strategy.json   # Expert positioning notes
│   │   └── companies/
│   │       ├── datadog/
│   │       │   ├── cover_letter.txt # Expert-reviewed
│   │       │   ├── answers.json
│   │       │   ├── submission_guide.md
│   │       │   └── company_intel.md # Expert company knowledge
│   │       └── ... (10-15 companies per category)
│   └── ... (2-4 categories)
├── interview_prep/
│   ├── star_stories.md              # 5 polished STAR stories
│   ├── behavioral_questions.md      # Q&A bank
│   ├── system_design_notes.md       # Per-category talking points
│   ├── why_company/                 # Per-company "why us" answers
│   │   ├── datadog.md
│   │   ├── stripe.md
│   │   └── ...
│   └── mock_interviews/
│       ├── session_1_notes.md
│       └── session_2_notes.md
├── salary_research/
│   ├── market_data.json             # Salary bands per company/role
│   ├── negotiation_playbook.md      # Scripts and strategies
│   └── equity_analysis.md           # RSU/option valuation
├── applications.json                # Full tracking
├── weekly_reports/
│   ├── week_1.md
│   ├── week_2.md
│   └── ...
└── follow_up_templates/
    ├── 1_week.txt
    ├── 2_week.txt
    └── 3_week.txt
```

---

### 2.3 Side-by-Side Comparison

| Feature | Tier 1: Position Finder | Tier 2: Career Readiness |
|---------|------------------------|--------------------------|
| Job discovery + matching | Yes (AI) | Yes (AI + expert curation) |
| Category identification | Suggested by AI | Validated by expert |
| Readiness Score | Lite (AI-only, keyword-based) | Full (expert-reviewed, 5 dimensions) |
| Improvement checklist | No | Yes (10 items, prioritized) |
| Resume per category | AI-generated | Expert-reviewed and positioned |
| Cover letters per company | AI-generated | Expert-reviewed |
| Screening answers | AI-generated | AI-generated + expert review |
| Submission guides | Yes | Yes |
| Company intelligence | No | Yes (expert knowledge) |
| Interview prep (STAR stories) | No | 5 polished stories |
| Mock interviews | No | 2 sessions |
| Salary research | No | Full research + negotiation script |
| Application tracking | Self-serve | Managed by expert |
| Weekly reports | No | Yes |
| Follow-up support | No | Yes (email templates + nudges) |
| Expert access | None | Throughout program |
| Guarantee | None | 3 interviews in 60 days |

---

## 3. Readiness Score Integration

### 3.1 The Funnel: Free Score -> Tier 1 -> Tier 2

```
STAGE 0: Free Lite Score (Marketing Tool)
    - User uploads resume + pastes 1 job description
    - Gets: single score (0-100) + top 3 gaps
    - Takes: 30 seconds
    - Purpose: Hook. "You're at 58%. Want to improve?"
    - CTA: "Get your full category assessment for $29" (Tier 1 entry)
         or "Let an expert build your readiness plan for $499" (Tier 2)
    |
    v
STAGE 1: Tier 1 Purchase (Position Finder)
    - User gets Lite Readiness Scores for 2-4 categories
    - Sees exactly where they stand per category
    - Gets AI-tailored resume + cover letters
    - Applies on their own
    - After 2-4 weeks of DIY applying...
    - If callbacks are low: "Your score in Category C is 64%. Tier 2 clients
      with expert guidance in this category average 78% and get 3x more callbacks."
    - CTA: "Upgrade to Career Readiness for $399 (credited from Tier 1 purchase)"
    |
    v
STAGE 2: Tier 2 Upgrade (Career Readiness Program)
    - Expert reviews everything from Tier 1
    - Full Readiness Assessment replaces Lite scores
    - 10-item checklist created
    - Resume rewritten with expert narrative positioning
    - Interview prep + mock interviews begin
    - 30+ applications tracked with guarantee
```

### 3.2 Score Implementation

**Lite Score (Tier 1 / Free):**
Automated. AI parses resume and job description, computes:
- Keyword overlap percentage (weighted by keyword importance)
- Years of experience match
- Skills coverage
- Title progression alignment

```json
{
  "category": "growth-saas-infrastructure",
  "lite_score": 64,
  "computed_at": "2026-04-01T10:00:00Z",
  "method": "automated",
  "breakdown": {
    "keyword_match": 58,
    "experience_alignment": 72,
    "skills_coverage": 60,
    "title_progression": 65
  },
  "top_gaps": [
    "Missing 'observability' - appears in 80% of JDs in this category",
    "No quantified impact metrics in recent role bullets",
    "Skills section doesn't lead with infrastructure keywords"
  ],
  "upgrade_prompt": "Expert review typically improves this score by 15-25 points"
}
```

**Full Score (Tier 2):**
Expert-reviewed. All Lite dimensions plus:
- Narrative strength (does your resume tell a compelling story?)
- Market competitiveness (how do you stack up against other candidates we have seen?)

```json
{
  "category": "growth-saas-infrastructure",
  "full_score": 81,
  "lite_score_was": 64,
  "improvement": 17,
  "computed_at": "2026-04-05T10:00:00Z",
  "method": "expert_reviewed",
  "expert": "Jiazhen Zhu",
  "breakdown": {
    "keyword_match": 82,
    "experience_alignment": 85,
    "skills_coverage": 78,
    "narrative_strength": 80,
    "market_competitiveness": 76
  },
  "expert_notes": "Strong infrastructure background but resume reads like a big-company manager. Reframed as a platform builder. Added observability narrative from monitoring work at Company X. Score jumped 17 points after checklist items 1-4 were completed.",
  "checklist_items_completed": 4,
  "checklist_items_total": 10
}
```

### 3.3 How the Score Drives Upgrades

The Readiness Score is the single most important conversion mechanism from Tier 1 to Tier 2. Here is why it works:

1. **It makes the gap visible.** A number is harder to ignore than a vague feeling. "You're at 64%" creates urgency.

2. **It shows what expert review adds.** "Tier 2 clients in this category average 81% after expert review" is a concrete value proposition.

3. **It correlates to outcomes.** After enough data: "Candidates with scores above 75% get callbacks 3x more often." This makes the upgrade feel like an investment, not an expense.

4. **It tracks progress.** Tier 2 clients see their score improve as they complete checklist items. This creates engagement and validates the program's value.

---

## 4. Pricing Structure

### 4.1 Tier 1: Position Finder

**Pricing:**
| Product | Price | Includes |
|---------|-------|---------|
| Single Application (trial) | $19 | 1 category resume + 1 cover letter + answers + guide |
| Category Bundle | $49 | 1 category resume + 5 cover letters + expert quick review |
| Search + 2 Categories | $149 | Job search + 2 category resumes + 10 cover letters + expert review |
| Search + 3 Categories | $199 | Job search + 3 category resumes + 15 cover letters + expert review |
| Extra Cover Letter | $9 | 1 additional company cover letter |

Marketing message: "Starting at $19 per application."

The $19 trial lets users experience the quality before committing to a bundle. Category bundles ($49) are the sweet spot — $49/5 = $9.80 per application, cheaper than the $19 trial. This creates natural upselling.

**Free tier (marketing funnel):**
- Free Lite Readiness Score for 1 category (resume + 1 JD upload)
- Free ATS score check (paste resume + JD, get 0-100 score)
- No tailoring, no cover letters, no packages

### 4.2 Tier 2: Career Readiness Program

**Single Price: $699**

Includes:
- Full Readiness Assessment (expert-reviewed) for up to 4 categories
- 10-item personalized improvement checklist
- Expert-reviewed resume for each category (up to 4)
- Cover letters for up to 30 companies
- 5 STAR stories (written + polished)
- 2 mock interview sessions
- Salary research for target companies
- Negotiation playbook
- Application tracking for 30+ applications
- Weekly status reports for 8 weeks
- Follow-up email templates
- Guarantee: 3 interviews in 60 days or full refund

**Why $699 and not $499 or $999:**
- $499 feels too cheap for an 8-week program with expert guidance and a guarantee. It signals low quality.
- $999 creates too much friction for someone upgrading from Tier 1 or buying on impulse.
- $699 is a deliberate mid-point: serious enough to attract committed candidates, accessible enough to not require a spouse conversation for most tech professionals.
- At $699, you need roughly 7 clients per month to hit $5K/month. That is achievable for a solo operator.

### 4.3 Upgrade Path Pricing

**Tier 1 to Tier 2 upgrade:**
- Full credit for Tier 1 purchase applied to Tier 2 price
- If they paid $149 for Tier 1 bundle: Tier 2 upgrade costs $699 - $149 = $550
- If they paid $49 for a single category: Tier 2 upgrade costs $699 - $49 = $650
- Upgrade window: 30 days from Tier 1 purchase

**Why full credit matters:**
- Removes the "I already paid for Tier 1" objection
- Makes Tier 1 feel risk-free ("worst case, this counts toward Tier 2")
- Encourages Tier 1 trial as a low-commitment entry point

### 4.4 Pricing Summary Table

| Product | Price | What You Get |
|---------|-------|-------------|
| Free Lite Score | $0 | 1 readiness score + ATS check |
| Single Category Package | $49 | 1 resume + 5 cover letters |
| Search + 2 Categories | $149 | Job search + 2 resumes + 10 cover letters |
| Search + 3 Categories | $199 | Job search + 3 resumes + 15 cover letters |
| Extra Cover Letter | $9 | 1 additional company cover letter |
| 10 Cover Letter Credits | $79 | 10 cover letters ($7.90 each) |
| 25 Cover Letter Credits | $175 | 25 cover letters ($7.00 each) |
| Career Readiness Program | $699 | Full program (see Tier 2 list) |
| Tier 1 -> Tier 2 Upgrade | $699 minus Tier 1 spend | Full credit applied |

### 4.5 Unit Economics

**Tier 1:**
- AI cost per $19 single app: ~$2.50 (resume + cover letter)
- AI cost per $49 category bundle: ~$4 (resume + 5 cover letters)
- Expert time per $49 bundle: ~15 min review → ~$19 at $75/hr
- Gross margin on $19 trial: 87%
- Gross margin on $49 bundle: 53% (including expert time)
- Gross margin on $149 bundle: 72%

**Tier 2:**
- AI cost (resumes, cover letters, STAR stories, interview prep): ~$25-30
- Expert time: ~8-12 hours over 8 weeks at self-valued $75/hr = $600-900
- Total cost per Tier 2 client: $625-930
- At $699 price: margins are thin to negative in Phase 1

**The Tier 2 margin problem and solution:**
At $699 with 8-12 hours of expert time, Tier 2 barely breaks even. This is acceptable in Phase 1 because:
1. The expert is the founder. Founder time is "free" during validation.
2. The outcome data collected from Tier 2 clients is extremely valuable.
3. As the expert gets faster with tooling, time per client drops from 12 hrs to 6 hrs.
4. After validation, price can increase to $899-999 for higher-touch service.

At scale with efficiency: 6 hrs expert time at $75/hr = $450 cost + $30 AI = $480. Revenue $699. Margin: 31%. Not great for a SaaS business, but strong for a services business with AI leverage.

---

## 5. Guarantee Structure (Tier 2 Only)

### 5.1 The Guarantee

**"3 Interviews in 60 Days, or Your Money Back."**

An "interview" is defined as: a live conversation (phone, video, or in-person) with a representative of the hiring company about a specific open role. This includes phone screens, recruiter calls, hiring manager conversations, and technical interviews. It does NOT include automated rejection emails, "we'll keep your resume on file" responses, or form-letter acknowledgments.

### 5.2 Why Only Tier 2

The guarantee requires controlled quality. Here is why it cannot apply to Tier 1:

| Factor | Tier 1 (No Guarantee) | Tier 2 (Guarantee) |
|--------|----------------------|-------------------|
| Resume quality | AI-generated, no expert review | Expert-reviewed + positioned |
| Category selection | User chooses (may choose wrong) | Expert validates (blocks bad choices) |
| Application volume | User controls (may send 3 apps) | Managed: 30+ tracked applications |
| Follow-up | None | Managed: weekly follow-up |
| Interview prep | None | Full prep: if they get a call, they convert |
| Expert oversight | None | Expert can course-correct in real time |

Tier 1 users control their own destiny. They might buy a great resume package and then never apply. They might apply to 3 companies and give up. They might bomb the phone screen. The expert cannot control any of this, so a guarantee would be irresponsible.

Tier 2 users are in a managed program. The expert controls category selection, resume quality, application volume, follow-up cadence, and interview readiness. If all of these are done correctly and the candidate still cannot get 3 interviews in 60 days, the program failed and a refund is justified.

### 5.3 Guarantee Conditions

To qualify for the money-back guarantee, the client must:

1. **Complete the onboarding process** within 7 days of purchase (provide resume, fill intake form, attend initial strategy call)
2. **Complete at least 7 of 10 checklist items** as directed by the expert
3. **Submit at least 25 applications** using the provided packages within the 60-day window
4. **Respond to expert check-ins** within 48 hours (cannot ghost for 2 weeks then claim guarantee)
5. **Apply to roles within the agreed categories** (cannot insist on applying to CEO roles when the expert recommended EM roles)
6. **Be legally authorized to work** in the target job market (visa situations that prevent hiring are outside program scope)

If ANY of these conditions are not met, the guarantee is void. This is not to be difficult. It is to ensure the guarantee covers program failure, not client disengagement.

### 5.4 Guarantee Economics

Assumption: With expert guidance + quality packages + 25+ applications, the expected interview rate is 15-25%. At 25 applications, that is 4-6 interviews. The guarantee threshold of 3 interviews is deliberately conservative.

**Expected guarantee claim rate: 5-10%**

At $699 per client and 5% refund rate:
- 20 clients = $13,980 revenue
- 1 refund = -$699
- Net: $13,281
- Effective revenue per client: $664

The guarantee costs about 5% of revenue but likely increases conversion by 30-50%. It is a strong net positive.

### 5.5 How to Present the Tier Separation

**On the pricing page:**

```
POSITION FINDER                    CAREER READINESS PROGRAM
Start at $49                       $699 (one-time)
--------------------------------   --------------------------------
AI-tailored resume per category    Everything in Position Finder, PLUS:
Cover letters per company          Expert Readiness Assessment
Submission guides                  10-Item Improvement Checklist
Lite Readiness Score               Expert Resume Positioning
Self-serve application             5 STAR Stories + Interview Prep
                                   2 Mock Interview Sessions
You apply. We prepare.             Salary Research + Negotiation
                                   30+ Applications Tracked
                                   8 Weeks of Expert Guidance
[Get Started - $49]
                                   GUARANTEED: 3 interviews in 60
                                   days or your money back.

                                   [Start Your Program - $699]
```

---

## 6. Data Schema Updates

### 6.1 New: categories.json (per client)

```json
{
  "client_id": "john-smith",
  "tier": "career_readiness",
  "categories": [
    {
      "id": "cat_growth_saas_infra",
      "name": "Growth-Stage SaaS Infrastructure",
      "label": "C",
      "status": "active",
      "readiness_score": {
        "lite": 64,
        "full": 81,
        "method": "expert_reviewed",
        "computed_at": "2026-04-05T10:00:00Z"
      },
      "resume_file": "categories/growth-saas-infrastructure/category_resume.pdf",
      "keywords": ["platform engineering", "observability", "Kubernetes", "multi-tenant", "CI/CD"],
      "positioning": "Platform builder who ships at growth-stage scale",
      "companies": [
        {
          "company": "Datadog",
          "job_id": "job_abc123",
          "title": "Senior Platform Engineer",
          "cover_letter_file": "categories/growth-saas-infrastructure/companies/datadog/cover_letter.txt",
          "status": "applied",
          "applied_at": "2026-04-10T10:00:00Z"
        },
        {
          "company": "Stripe",
          "job_id": "job_def456",
          "title": "Infrastructure Engineer",
          "cover_letter_file": "categories/growth-saas-infrastructure/companies/stripe/cover_letter.txt",
          "status": "interview",
          "applied_at": "2026-04-08T10:00:00Z"
        }
      ]
    },
    {
      "id": "cat_bigtech_infra_ic",
      "name": "BigTech Infrastructure (IC Track)",
      "label": "A",
      "status": "active",
      "readiness_score": {
        "lite": 71,
        "full": null,
        "method": "automated"
      },
      "resume_file": "categories/bigtech-infrastructure-ic/category_resume.pdf",
      "keywords": ["SLO/SLI", "incident management", "distributed systems", "capacity planning"],
      "positioning": "Reliability engineer at planet-scale",
      "companies": []
    }
  ],
  "checklist": {
    "items": [
      {
        "id": 1,
        "priority": "high",
        "description": "Rewrite professional summary - currently reads as big-company manager",
        "status": "completed",
        "completed_at": "2026-04-03T10:00:00Z"
      },
      {
        "id": 2,
        "priority": "high",
        "description": "Add quantified impact to Bullet 3 of Role X",
        "status": "in_progress",
        "completed_at": null
      }
    ],
    "completed_count": 4,
    "total_count": 10
  },
  "guarantee": {
    "eligible": true,
    "start_date": "2026-04-01",
    "deadline": "2026-05-31",
    "interviews_achieved": 2,
    "interviews_required": 3,
    "conditions_met": {
      "onboarding_complete": true,
      "checklist_7_of_10": false,
      "applications_25_plus": true,
      "responsive_to_checkins": true,
      "agreed_categories": true,
      "work_authorized": true
    }
  }
}
```

### 6.2 Updated: client directory structure

```
data/clients/{name}/
├── candidate.yaml                   # Profile (unchanged)
├── categories.json                  # NEW: category assignments + scores + checklist
├── tier.json                        # NEW: tier info + purchase + upgrade status
├── resumes/
│   └── base.docx                    # Original resume
├── categories/                      # NEW: replaces flat packages/
│   ├── growth-saas-infrastructure/
│   │   ├── category_resume.pdf
│   │   ├── category_resume.docx
│   │   ├── category_strategy.json
│   │   └── companies/
│   │       ├── datadog/
│   │       │   ├── cover_letter.txt
│   │       │   ├── answers.json
│   │       │   ├── submission_guide.md
│   │       │   └── company_intel.md    # Tier 2 only
│   │       └── stripe/
│   │           └── ...
│   └── bigtech-infrastructure-ic/
│       └── ...
├── interview_prep/                  # Tier 2 only
│   ├── star_stories.md
│   ├── behavioral_questions.md
│   ├── system_design_notes.md
│   ├── why_company/
│   └── mock_interviews/
├── salary_research/                 # Tier 2 only
│   ├── market_data.json
│   ├── negotiation_playbook.md
│   └── equity_analysis.md
├── jobs.json                        # Job search results
├── applications.json                # Application tracking
├── resumes.json                     # Resume metadata
└── weekly_reports/                  # Tier 2 only
    └── ...
```

### 6.3 New: tier.json (per client)

```json
{
  "client_id": "john-smith",
  "current_tier": "career_readiness",
  "tier_history": [
    {
      "tier": "position_finder",
      "purchased_at": "2026-03-28T10:00:00Z",
      "product": "search_plus_2_categories",
      "price_paid": 149,
      "categories_included": 2,
      "cover_letters_included": 10
    },
    {
      "tier": "career_readiness",
      "purchased_at": "2026-04-01T10:00:00Z",
      "product": "career_readiness_program",
      "price_paid": 550,
      "upgrade_credit": 149,
      "full_price": 699,
      "program_start": "2026-04-01",
      "program_end": "2026-05-27",
      "guarantee_deadline": "2026-05-31"
    }
  ],
  "usage": {
    "categories_created": 3,
    "cover_letters_generated": 18,
    "cover_letter_credits_remaining": 12,
    "applications_tracked": 22,
    "interviews_achieved": 2,
    "mock_interviews_used": 1,
    "mock_interviews_remaining": 1,
    "checklist_items_completed": 6
  }
}
```

---

## 7. Implementation Priority

### Phase 1 (Week 1-2): Category System + Tier 1

1. Define category taxonomy in code (the 8 categories above as a config file)
2. Build category assignment logic: given a list of jobs, cluster them into categories
3. Build category resume generation: one resume per category, not per job
4. Build per-company cover letter generation within a category
5. Build Lite Readiness Score (automated, keyword-based)
6. Update file structure to use categories/ directory pattern
7. Update CLAUDE.md with category-aware workflow

### Phase 2 (Week 3-4): Tier 2 Additions

1. Build Full Readiness Assessment workflow (expert fills in narrative + scores)
2. Build 10-item checklist generator (AI drafts, expert reviews/edits)
3. Build STAR story generator
4. Build interview prep package generator
5. Build salary research template
6. Build application tracking with weekly report generation
7. Build guarantee tracker (conditions checklist, interview counter, deadline)

### Phase 3 (Week 5-6): Upgrade Path + Free Tools

1. Build free Lite Score web tool (upload resume + JD, get score)
2. Build Tier 1 -> Tier 2 upgrade flow with credit tracking
3. Build tier.json and categories.json persistence
4. Build usage tracking (cover letter credits, mock interview sessions)
5. Update operator dashboard to show tier distribution and upgrade rates

---

## 8. Key Decisions and Rationale

**Why 8 categories and not 4 or 12:**
4 is too coarse. "BigTech" lumps Google SRE and Google PM together, but they need completely different resumes. 12 is too fine. The difference between "Growth-Stage Data Platform" and "Growth-Stage ML Platform" is small enough that one resume covers both. 8 hits the sweet spot where each category has meaningfully different resume requirements.

**Why $49 per category and not $15-25 per company:**
Per-company pricing ($15-25) from the original business report makes sense when every company gets a unique resume. With categories, the resume is the expensive part (AI + expert time), and cover letters are cheap. $49 per category correctly prices the resume work. $9 per additional cover letter correctly prices the incremental company-specific work.

**Why $699 for Tier 2 and not $499:**
$499 / 8 weeks = $62/week. That is less than a single therapy session. For a program that includes expert guidance, mock interviews, salary research, and a guarantee, $499 signals "this cannot be very good." $699 / 8 weeks = $87/week. That feels proportionate to the value. It is also low enough that someone earning $200K+ (the target market) does not hesitate.

**Why the guarantee requires 25 applications:**
At a 15% interview rate (conservative for expert-guided applications), 25 applications yields 3.75 expected interviews. The guarantee threshold of 3 is below the expected value, making it a confident bet. At 10 applications, expected interviews = 1.5, and the guarantee becomes risky. 25 is the minimum where the math works reliably.

**Why categories map to readiness scores:**
A single readiness score is meaningless. "You are 72% ready" -- ready for what? Category-specific scores give actionable intelligence: "You are 81% ready for Growth SaaS roles but only 55% ready for FAANG." This helps the user (and the expert) focus effort where it matters and avoid wasting applications on categories where they are not competitive.
