---
name: debrief
description: Post-interview debrief — analyze what happened, identify concerns, prepare for next round. Usage: /debrief [app_id]
user_invocable: true
---

# Post-Interview Debrief

After an interview, analyze what happened and prepare for what's next.

## Step 1: Get Interview Context

1. If app_id provided, load the application and job details from applications.json and jobs.json
2. Ask the user:
   ```
   Tell me about the interview:
   - Who interviewed you? (recruiter, HM, panel?)
   - What type? (phone screen, technical, behavioral, system design?)
   - How long did it last?
   - What questions did they ask? (as many as you remember)
   - How did you answer the key questions?
   - Any moments where the interviewer seemed concerned, confused, or especially engaged?
   - Did they mention next steps or timeline?
   - How do YOU feel it went? (1-10)
   ```

## Step 2: Analyze (PAUSE for expert input if available)

3. Based on what the user described, analyze:

   ```
   Interview Debrief: [Company] - [Title]
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

   WHAT WENT WELL:
   - [Specific positive signals from the user's account]
   - "Interviewer asked follow-up questions about X — that's a strong interest signal"

   POTENTIAL CONCERNS:
   - [Areas where the interviewer may have doubts]
   - "You mentioned the interviewer paused when you discussed Y — they may be
     concerned about your depth in this area"

   LIKELY DECISION FACTORS:
   - Based on this company's interview style and the role requirements:
   - [What the debrief committee will probably discuss]
   - "For this role, system design depth is the #1 differentiator.
     Your answer on scaling was strong but lacked cost analysis."

   WHAT TO PREPARE IF THERE'S A NEXT ROUND:
   - [Specific improvements for next round]
   - "Prepare a deeper answer on cost optimization — they clearly care about this"
   - "Have a concrete example of cross-functional leadership ready"
   ```

4. If expert is available, prompt:
   ```
   EXPERT INPUT:
   Based on this debrief, what's your read?
   - Do you know this company's interview process?
   - Any insider knowledge about what they focus on in the next round?
   - Should the candidate do anything specific before the next round?
   ```

## Step 3: Action Plan

5. Generate specific next steps:
   ```
   YOUR ACTION PLAN:
   1. Send thank-you email within 24 hours (draft below)
   2. Prepare deeper answer on [topic] for round 2
   3. Review these STAR stories: [specific stories from interview_prep]
   4. If no response by [date]: follow up with [template]
   ```

6. Draft a thank-you email:
   ```
   Subject: Thank you — [Role] conversation

   Hi [Interviewer],

   Thank you for taking the time to discuss the [Role] position today.
   I especially enjoyed our conversation about [specific topic discussed].

   [One sentence reinforcing your fit, addressing any concern identified]

   Looking forward to the next steps.

   Best,
   [Name]
   ```

## Step 4: Record & Learn

7. Save debrief to `data/applications.json` (add to notes field) and `data/metrics/outcomes.json`
8. If diagnosis exists, note which interview prep items were tested:
   ```
   Debrief linked to diagnostic fix #[N]: [description]
   Interview tested: [which STAR stories, which technical areas]
   Result pending — update with /update-outcome when you hear back
   ```

## Step 5: Pattern Recognition (if enough debriefs exist)

9. If the user has done 3+ interviews, show patterns:
   ```
   ACROSS YOUR INTERVIEWS:
   - You consistently struggle with: [pattern] — practice this
   - You consistently excel at: [pattern] — keep doing this
   - Companies that advanced you: asked about [topics]
   - Companies that rejected you: focused on [topics]
   → Recommendation: prioritize companies where [your strength] matters most
   ```
