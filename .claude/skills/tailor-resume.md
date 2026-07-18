---
name: tailor-resume
description: Tailor resume for a specific job with strategic guidance. Usage: /tailor-resume <job_id>
user_invocable: true
---

# Tailor Resume

## Pre-Step: Load Diagnosis Context

0. Check if `data/diagnostic.json` exists. If yes, load it and show:
   ```
   Diagnosis context: Your core problem is [X].
   This tailoring will specifically address:
   - Fix [N]: [description from diagnosis]
   - Target category: [category] (diagnosis score: [X])
   ```
   The tailoring should PRIORITIZE fixes identified in the diagnosis, not just generic keyword matching.

## Step 0: JD Keyword Analysis (PAUSE)

1. Read the job from `data/jobs.json` by job_id — get full description
2. Read the base resume file (path from `data/config/candidate.yaml` → `resume.file`)
3. Analyze the JD and present keyword analysis to operator:
   ```
   JD Analysis: [Company] - [Title]

   Must-have skills (mentioned 3+ times in JD):
   - [keyword1] (Nx) — IN your resume / MISSING / WEAK
   - [keyword2] (Nx) — IN / MISSING / WEAK
   ...

   Nice-to-have skills (mentioned 1-2 times):
   - [keyword3] (Nx) — IN / MISSING / WEAK
   ...

   Resume keyword coverage: X/Y keywords present (Z%)

   JD emphasis areas (by weight in description):
   1. [Theme A] (~40% of JD) — your resume coverage: strong/moderate/weak
   2. [Theme B] (~25% of JD) — coverage: strong/moderate/weak
   3. [Theme C] (~20% of JD) — coverage: strong/moderate/weak
   4. [Theme D] (~15% of JD) — coverage: strong/moderate/weak
   ```

4. Ask operator for strategic guidance:
   ```
   Which areas should I prioritize in tailoring?
   Examples: "Emphasize cost optimization — they clearly care about it",
   "Play up the distributed systems work from [Company X]",
   "De-emphasize the legacy migration project, it's not relevant",
   "This is a people-management heavy role — lead with leadership",
   "Keep it conservative, this is a traditional finance company"
   Your guidance:
   ```

## Step 1: Score Original Resume

5. Score the original resume (0-100) against the JD:
   - Keyword overlap (how many JD keywords appear in resume)
   - Skills alignment (technical + soft skills match)
   - Experience relevance (bullet points matching JD themes)

## Step 2: Generate Two Options

6. Generate TWO tailored versions incorporating operator's guidance:

   **Option A (Conservative)**:
   - Reorder skills to put JD-matching first
   - Light keyword injection in 2-3 bullets
   - Minor summary adjustment
   - Keep all original content structure
   - Expected score improvement: +5-10 points

   **Option B (Aggressive)**:
   - Rewrite professional summary to target this specific role
   - Reorder skills + add missing skills the candidate genuinely has
   - Rewrite 5-8 bullets to emphasize JD themes with natural keyword use
   - Restructure sections to lead with most relevant experience
   - Expected score improvement: +15-25 points

   **NEVER fabricate**: Company names, job titles, dates, degrees stay unchanged.

   **Writing discipline** (applies to both options):
   - No cliches or filler: "passionate about", "leverage my skills", "drive results", "hit the ground running"
   - No buzzword without concrete backing — every claim needs a specific example or number behind it
   - First person, active voice; demonstrate, don't state ("built X serving Y users" not "strong builder")
   - Prefer the JD's exact term when it truthfully applies (ATS matches are often literal): "observability" over "monitoring" if the work qualifies

   **The interview backtrack test** (the line between reframing and fabricating): could the candidate explain this bullet in an interview without saying "well, what I actually meant was..."? Apply three zones:
   - **OK**: reordering to lead with what's relevant; natural synonyms for the target domain; emphasizing one aspect of a broad role
   - **Gray zone — flag it**: combining academic + industry experience into one claim that reads as all-industry; using the posting's specific terminology when the actual work was adjacent but not the same. Every gray-zone bullet gets collected and surfaced in Step 3 for an explicit keep/soften/drop decision.
   - **Never**: claiming experience the candidate doesn't have; implying a domain they haven't worked in

   If experience match with the JD is fundamentally weak (most requirements would need gray-zone stretching), warn the operator before drafting Option B rather than after.

## Step 3: Present Side-by-Side (PAUSE)

7. Show operator the comparison:
   ```
   Option A (Conservative) — Score: [before] → [after A]
   Option B (Aggressive) — Score: [before] → [after B]

   Key differences:

   SUMMARY:
   A: "[minor tweak]"
   B: "[full rewrite]"

   SKILLS (top 10):
   A: [reordered list]
   B: [reordered + added list]

   TOP 3 BULLET CHANGES:
   A: "[original] → [light edit]"
   B: "[original] → [substantial rewrite]"

   Reasoning: Option B scores higher because it addresses [Theme A]
   which accounts for ~40% of JD weight. Option A is safer if the
   candidate prefers minimal changes.
   ```

8. If any gray-zone bullets were flagged in Step 2, list them before asking for a choice:
   ```
   ⚠ Stretch check — these bullets are reframed toward the JD but sit in the gray zone:
   1. "[bullet]" — stretch because [reason]. Keep / soften / drop?
   ```

9. Ask operator:
   ```
   Which option? Or hybrid guidance?
   Examples: "Option B", "Option B summary but keep Option A bullets",
   "Option A but also add Kubernetes to skills", "Neither — here's what I want..."
   Your choice:
   ```

## Step 3.5: Reviewer Agent (Hiring Manager Proxy)

After the operator picks an option, spawn a **reviewer subagent** (Agent tool, general-purpose) to critique the chosen draft before generating the file. The reviewer gets a fresh context — pass the draft text, the JD, and the candidate's profile summary **inline in the prompt**; do not make it re-read files.

Reviewer's tasks, in order:
1. **Research the company** (WebSearch/WebFetch): recent news, strategic priorities, team/department context, culture signals
2. **Critique the draft** against the JD and that research, returning two parts:
   - **Part A — structured edits**: a JSON array of `{"old_string", "new_string", "reason"}` — mechanical replacements the drafter can apply directly. Only for edits where the exact current text can be quoted.
   - **Part B — narrative suggestions**, one entry per category even if the finding is "no issues" (silence reads as skipped): *missed keywords/requirements*, *company-specific angles* (connections between the candidate's experience and the company's priorities), *action-oriented reframing* (passive/generic phrasing to restructure), *tone and style* (cliches, hedging, register)
3. **Honesty rule carries over**: the reviewer never suggests fabricating; genuine gaps get framing suggestions, not cover-ups.

Back in the main context, apply the feedback:
- Part A edits: apply directly, skipping any that would fail the backtrack test
- Part B suggestions: apply with judgment. **Verify every company-specific claim independently before including it** — do not trust reviewer research at face value; an unverified "fact" in an application is worse than none.
- Show the operator a short digest: what the reviewer found, what was applied, what was rejected and why.

## Step 4: Generate DOCX

9. Based on operator's choice, generate the final tailored resume
10. Use the `/docx` skill to create a DOCX file, save to `data/resumes/tailored_{company}_{date}.docx`
11. Record in `data/resumes.json`:
    ```json
    {
      "id": "res_<8char>",
      "file_path": "data/resumes/tailored_{company}_{date}.docx",
      "is_base": false,
      "tailored_for_job_id": "job_xxx",
      "strategy": "aggressive",
      "ats_score": 85,
      "operator_guidance": "Emphasized distributed systems and cost optimization",
      "created_at": "ISO timestamp"
    }
    ```

## Step 4.5: Verify the Artifact (MANDATORY)

The content being right does not mean the file is right — ATS parsers read the file's extracted text, not what a human sees. Verify the generated DOCX before confirming:

1. **Extract the text layer** (e.g. `python3 -c` with `python-docx`, or `pdftotext -layout` if a PDF was produced). If no extraction tool is available, note the degraded check in the final summary and verify against a full visual read instead.
2. **Parseability checks** on the extracted text:
   - Email and phone survive as literal text (not only inside headers/graphics — some parsers skip those)
   - Reading order matches visual order; no interleaved sections
   - No garbage runs or replacement characters
   - Every role and degree keeps its dates
3. **Keyword coverage** — reuse the JD keyword list from Step 0 (do not re-derive), match against the **extracted text**, and report four states:

   | Keyword | Priority | Status | Note |
   |---------|----------|--------|------|
   | ... | must-have / nice-to-have | covered / synonym-only / missing (have it) / missing (gap) | where it appears, or why absent |

   - **covered** — exact term present
   - **synonym-only** — concept present under a different term; if the JD's exact term truthfully applies, switch to it
   - **missing (have it)** — candidate genuinely has this skill but the resume never says it: add it where it fits (prefer experience bullets over the summary), regenerate, re-verify
   - **missing (gap)** — genuine gap: leave it. Never stuff keywords — gaps get addressed in the cover letter's framing, not hidden in the resume.

Do not proceed to Step 5 until parseability passes and every "missing (have it)" is resolved.

## Step 5: Confirm

12. Show final summary:
    ```
    Tailored resume saved: data/resumes/tailored_google_2026-03-27.docx
    Strategy: [option chosen]
    ATS Score: [before] → [after] (+[improvement])
    Key changes: [2-3 sentence summary]
    Operator guidance applied: "[what they said]"
    ```
13. Ask: "Ready to proceed to application, or want to adjust further?"
