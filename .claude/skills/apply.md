---
name: apply
description: Apply to a job with pre-apply strategy. Usage: /apply <job_id>
user_invocable: true
---

# Apply to Job

## Step 1: Pre-Apply Briefing (PAUSE)

1. Read the job from `data/jobs.json` by job_id
2. Read `data/config/candidate.yaml` for personal info
3. Find tailored resume from `data/resumes.json` for this job (or use base resume)
4. Determine platform from job URL:
   - `boards.greenhouse.io` → Greenhouse (API)
   - `jobs.lever.co` → Lever (API)
   - `linkedin.com` → LinkedIn (browser)
   - `indeed.com` → Indeed (browser)
   - `myworkdayjobs.com` / `myworkdaysite.com` → Workday (browser)

5. Present pre-apply briefing to operator:
   ```
   Pre-Apply Briefing: [Company] - [Title]

   Method: [Greenhouse API / Lever API / LinkedIn Browser / etc.]
   Resume: [filename] (ATS score: [score])
   Cover letter: [prepared / not prepared]

   Field values:
   - Name: [from yaml]
   - Email: [from yaml]
   - Phone: [from yaml]
   - LinkedIn: [from yaml]
   - Location: [from yaml]

   Strategic context:
   - [Any other open roles at this company found in jobs.json]
   - [Company info from JD: team size, growth stage, tech stack]
   - [Time since job posted]
   ```

6. Ask operator for strategic guidance:
   ```
   Before I submit, any adjustments?
   Examples:
   - "Write a custom cover letter emphasizing cost optimization wins"
   - "Reach out to the hiring manager on LinkedIn first"
   - "Wait until Monday to submit (better timing)"
   - "Add my GitHub URL: github.com/xxx"
   - "Skip this one — not a good fit after reading more"
   - "Apply to the other role at this company too"
   Your guidance (or 'submit' to proceed):
   ```

7. If operator says "cover letter about X":
   - Write a tailored cover letter focused on X
   - Show it to operator for review
   - Incorporate feedback if any

8. If operator says "skip":
   - Add to `data/applications.json` with status "skipped" and operator's reason
   - Move on

9. If operator says "LinkedIn outreach":
   - Draft a brief LinkedIn message to the hiring manager
   - Show it to operator
   - Note: actual sending is manual (operator sends it themselves)

## Step 2: Submit — Greenhouse (API first, browser fallback)

If platform is Greenhouse:
- Try API first: `submit_greenhouse(job_url, resume_path, first_name, last_name, email, phone, linkedin_url, website_url, cover_letter)`
- If API returns 401/403: tell operator "Greenhouse API requires employer API key for this company. Switching to browser submission."
- Fall back to browser method (Step 4)

## Step 3: Submit — Lever (API first, browser fallback)

If platform is Lever:
- Try API first: `submit_lever(job_url, resume_path, name, email, phone, org, linkedin_url, github_url, portfolio_url)`
- If API returns 401/403: tell operator "Lever API not available for this employer. Switching to browser submission."
- Fall back to browser method (Step 4)

## Step 4: Submit — Browser (LinkedIn / Indeed / Workday / API fallback)

Browser sessions use the persistent profile at `data/browser-profile/` with anti-detection patches from `data/stealth.js` (see "Browser Session Setup" and platform risk warnings in CLAUDE.md — LinkedIn automation carries ~5-8% account restriction risk; Indeed's Cloudflare frequently blocks automation).

**First-time only**: If operator hasn't logged into LinkedIn in the browser yet, say:
"Before I can apply on LinkedIn, you need to log in once. I'll open the browser — please log into LinkedIn, then tell me to continue."

If platform requires browser:
1. `browser_navigate(job_url)`
2. `browser_snapshot()` — read the form structure
3. Match form fields to candidate info from candidate.yaml
4. Fill fields one by one: `browser_type(ref, value)`, `browser_select(ref, values)`
5. Upload resume file when file input found
6. For unknown/custom questions: ASK THE OPERATOR for the answer
7. `browser_screenshot()` — show filled form to operator
8. Say: "Form filled. Ready to submit?"
9. WAIT for explicit operator approval
10. Click submit button
11. `browser_screenshot()` — capture confirmation

## Step 5: Post-Submit

12. Update `data/applications.json`:
    ```json
    {
      "id": "app_<8char>",
      "job_id": "[job_id]",
      "resume_file": "[path to resume used]",
      "cover_letter": "[text if written, empty if not]",
      "status": "submitted",
      "platform": "[platform]",
      "submitted_at": "[ISO timestamp]",
      "operator_notes": "[any strategic notes from operator]",
      "notes": "",
      "created_at": "[ISO timestamp]"
    }
    ```

13. Show confirmation:
    ```
    Submitted: [Company] - [Title]
    Application ID: [app_id]
    Method: [API / Browser]
    Resume: [filename]
    Cover letter: [yes/no]

    Track with /job-status or update outcome with /update-outcome

    This application is testing diagnosis fix: [fix description from diagnostic.json]
    Report the outcome in 5-7 days to verify the fix worked.
    (Report outcome → earn 1 free cover letter credit)
    ```

## Safety
- NEVER submit without operator approval
- CAPTCHA: tell operator "Please solve the CAPTCHA in the browser, then tell me to continue"
- Salary/visa/work auth: confirm values with operator before filling
- **Knockout questions are instant, unreviewed rejections** — application-form screeners (work authorization, minimum years, location, shift availability) auto-reject on a wrong answer before any human or resume screen. In the pre-apply briefing, list every screening question against the JD's hard requirements, flag any where the candidate's true answer fails the requirement (apply anyway is usually wasted quota), and never shade an answer to pass a knockout — that's fabrication with legal exposure, not tailoring
- Max 15 applications per day, 3-min delay between browser submissions
