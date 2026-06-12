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

8. Ask operator:
   ```
   Which option? Or hybrid guidance?
   Examples: "Option B", "Option B summary but keep Option A bullets",
   "Option A but also add Kubernetes to skills", "Neither — here's what I want..."
   Your choice:
   ```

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
