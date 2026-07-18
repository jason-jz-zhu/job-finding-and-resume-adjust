---
name: interview-prep
description: Build a stage-specific interview prep pack for a tracked application, with optional mock interview. Usage: /interview-prep [company]
user_invocable: true
---

# Interview Prep

`/tailor-resume` and `/apply` optimize what the company **reads**; this skill optimizes what the company **hears**. The bridge is consistency: the interviewer has read the submitted resume, so everything prepared here must match what that document claims.

**Tier gating (operator mode)**: the full prep pack + mock interview is a Tier 2 (`career_readiness`) feature. For Tier 1 clients, provide the "likely questions" list only, and surface the upgrade prompt: "Full prep pack, STAR mapping, and mock interviews are part of the Career Readiness Program."

## Step 1: Identify the Application

1. If a company argument was given, match it against `data/applications.json` (case-insensitive). Otherwise list applications with status `interview` (or recently `screening`) and ask which one.
2. Load the application context, preferring the archive (written by `/update-outcome`):
   - `data/applications_archive/{company}_{role}/` — the **submitted** resume copy, `job_posting.md`, and `outcome.md` (stages reached + feedback from earlier rounds)
   - Fallbacks if the archive doesn't exist: resume via `resume_file` in applications.json, JD via jobs.json. State plainly what's missing rather than guessing, and note that `/update-outcome` builds the archive for next time.
   - **The archived resume is what the interviewer read** — prep against that version, not the latest tailored one.
3. Ask what this interview is (skip anything outcome.md already records): stage (recruiter screen / hiring manager / technical or panel / final), date, format, interviewer names and titles if known.

## Step 2: Company Research (Interview-Focused)

1. Research: company website and mission, recent news, the team if identifiable, culture signals.
2. **Interviewer angle** (if names are known): look up their public professional profile. A hiring manager probes team fit and motivation; a senior engineer probes technical depth; HR probes the timeline. Note the likely angle per interviewer — public information only, no speculation.
3. **Conversation hooks**: 2-3 recent, verifiable company specifics the candidate can reference naturally.
4. **Verify before using**: every company claim that goes in the pack must be independently confirmed. An unverified "fact" delivered confidently in an interview is worse than no fact.

## Step 3: Build the Prep Pack

### 1. Likely questions
Derive from four sources, in priority order:
1. **Recorded feedback from earlier stages** (outcome.md) — anything flagged, doubted, or left unresolved will come back
2. **The application's known gaps** (from the diagnostic, the tailoring session's gap analysis, or a fresh resume-vs-JD comparison) — the weakest matches are the likeliest probes. For each, prepare an honest bridge answer: acknowledge the gap → connect adjacent experience → show the learning path. **Never prepare an answer that invents experience.**
3. **The JD's stated requirements**, competency by competency
4. **The stage type** — screens get motivation/timeline questions; technical rounds get the JD's stack; finals get values, salary, and "any reservations"

### 2. STAR answer mapping
Read STAR examples from `data/config/candidate.yaml` (`star_examples` section) if present. Map them to the likely questions. For questions no existing example covers, draft new STAR answers **grounded strictly in resume/profile facts** — arranged, not embellished. Offer to save approved new examples back to candidate.yaml.

### 3. Consistency brief
List the specific claims the **submitted** resume makes (numbers, achievements, skills emphasized) that the interviewer is most likely to probe. State the rule plainly: **no claim in the room that isn't on the paper, and every claim on the paper must be defensible in depth.**

### 4. Tough questions, customized
"Why did you leave X?", "You don't have [skill]", "Why this company specifically?" — the last one must use the verified hooks from Step 2, never a generic line.

### 5. Questions to ask
4-6 questions matched to the stage: role/team questions at screens, tech/growth questions at technical rounds, culture/leadership questions by the final round (last chance to detect a deal-breaker). Cut any question the research already answers publicly — asking it signals you didn't look.

Save the pack to `data/applications_archive/{company}_{role}/interview_prep_{stage}.md` (one file per stage — earlier packs remain as history). Present it in chat as well.

## Step 4: Offer a Mock Interview (Tier 2)

If the user wants to practice, run the roleplay in this conversation:
1. Warm-up ("tell me about yourself")
2. Role-specific technical questions from the JD's stack
3. 1-2 behavioral questions tied to the posting's competencies
4. One tough question or curveball
After each answer: brief feedback — what worked, what to sharpen, which STAR example would have served better.

## Step 5: Close the Loop

End with: "After the interview, run `/debrief` to log how it went and `/update-outcome` to record the stage — feedback from this round is the highest-value input for the next round's prep, and resolved outcomes feed your `/diagnose` calibration."

## Important Rules

1. **Consistency with the submitted documents** — prep must never contradict the archived resume or coach claims beyond it.
2. **Honesty on gaps** — bridge answers (acknowledge → adjacent experience → learning path), never invented experience.
3. **Verified research only** — company specifics enter the pack only after independent confirmation; interviewer notes stick to public professional information.
4. **Stage-appropriate** — a screen pack and a final-round pack are different documents; earlier-stage feedback outranks generic question lists.
5. **Write only to the application archive** — this skill never edits profile, diagnostic, or tracking files (except appending user-approved STAR examples to candidate.yaml on explicit request).
