---
name: ats-score
description: Check your resume's ATS compatibility score against a job description. Usage: /ats-score
user_invocable: true
---

# ATS Compatibility Score

Analyze how well a resume matches a specific job description. Returns a 0-100 score with actionable gaps.

## Step 1: Get Inputs

1. Ask user to provide:
   - Resume: file path, or paste text, or use current client's resume
   - Job description: paste text, or provide a job_id from jobs.json, or paste a URL

2. Read both documents fully.

## Step 2: Keyword Analysis

3. Extract the top 30 keywords/phrases from the JD, ranked by frequency and importance:
   - Technical skills (languages, frameworks, tools)
   - Domain concepts (distributed systems, cost optimization, etc.)
   - Soft skills (leadership, stakeholder management)
   - Qualifications (years of experience, degree level)

4. For each keyword, check if it appears in the resume:
   - **IN**: keyword or clear synonym appears in resume
   - **WEAK**: related concept mentioned but not the exact term
   - **MISSING**: not found at all

## Step 3: Compute Score

5. Score formula (0-100):
   - Keyword match (40%): % of top 30 JD keywords found in resume
   - Skills alignment (25%): technical skills overlap
   - Experience relevance (20%): how directly past roles match JD themes
   - Formatting (15%): has summary, has quantified bullets, clean structure

## Step 4: Present Results

6. Show the score with breakdown:
   ```
   ATS Score: 68/100

   Breakdown:
   - Keyword match: 62/100 (18 of 30 keywords found)
   - Skills alignment: 75/100 (9 of 12 required skills)
   - Experience relevance: 70/100 (recent roles align well)
   - Formatting: 65/100 (summary present, but only 3 of 12 bullets quantified)

   TOP MATCHES (in your resume):
   ✓ distributed systems, Kubernetes, Python, team leadership, AWS

   CRITICAL GAPS (missing from resume):
   ✗ cost optimization (mentioned 5x in JD)
   ✗ incident management (mentioned 3x)
   ✗ observability (mentioned 3x)

   WEAK MENTIONS (present but not prominent):
   ~ "monitoring" found, but JD says "observability" — use their exact term
   ~ "reduced costs" found once, JD emphasizes "cost optimization" 5 times

   QUICK FIXES (to improve score by 10-15 points):
   1. Add "cost optimization" to summary and 2 bullet points
   2. Replace "monitoring" with "observability" throughout
   3. Add "incident management" — reference your on-call experience
   4. Quantify 5 more bullet points with numbers
   ```

## Step 5: Next Steps

7. Offer actions:
   - "Want me to tailor your resume to fix these gaps? → /tailor-resume"
   - "Want to check against another JD? → /ats-score again"
   - "Want the full readiness assessment? → /assess-readiness"
