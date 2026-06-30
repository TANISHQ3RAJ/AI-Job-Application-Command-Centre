# OpenCode Prompt — AI Job Application Command Centre (Lemma SDK)

Paste this whole thing into OpenCode as your first message in the project folder.

---

I'm building "AI Job Application Command Centre" for the Gappy AI x Lemma SDK hackathon (problem statement: students/grads applying to many jobs across portals, referrals, email, LinkedIn — need one place to track applications, parse job descriptions, get resume suggestions, draft recruiter messages, and prep for interviews).

I want to build this using **Lemma** (open-source SDK at github.com/lemma-work/lemma-platform, docs at lemma.work/docs) as the backend infrastructure layer — NOT a generic Express/Django backend. Lemma gives me tables, agents, workflows, functions, permissions, and apps as first-class primitives, and I need to use it meaningfully (judges score "SDK utilisation" at 15%, and product/execution at 50% combined).

## Step 0 — Setup
I'm using Lemma Cloud (not self-hosting). Please:
1. Check if `lemma-terminal` CLI is installed; if not, install it with `uv tool install lemma-terminal`
2. Run `lemma servers cloud --use`
3. Run `lemma auth login` and pause for me to complete login in the browser
4. Run `lemma skills install` so you (the coding agent) pick up Lemma's pod-building skills automatically
5. Confirm setup by running `lemma pod create job-cmd-centre --with-starter`

## Step 1 — Data model (Tables)
Create a table called `applications` with these fields:
- `company` (text, required)
- `role` (text, required)
- `jd_text` (long text) — pasted job description
- `jd_skills` (text) — extracted required skills, comma-separated, filled by agent
- `jd_seniority` (text) — extracted seniority level, filled by agent
- `status` (select: Saved, Applied, Interviewing, Offer, Rejected, Withdrawn)
- `source` (select: LinkedIn, Referral, Email, Company Portal, Other)
- `applied_date` (date)
- `resume_suggestions` (long text) — output of resume gap analysis agent
- `draft_message` (long text) — output of outreach drafter agent
- `interview_notes` (long text) — output of interview prep agent
- `priority` (select: High, Medium, Low)
- `next_action` (text)
- `next_action_date` (date)

Also create a table called `resume_profile` with:
- `full_resume_text` (long text) — my base resume content
- `key_skills` (long text)
- `experience_summary` (long text)
- `target_roles` (text)

(Only one row in `resume_profile` is needed — it's my single source-of-truth profile that every agent reads from.)

## Step 2 — Agents
Build these four Lemma agents, each scoped ONLY to the tables/fields it needs (use Lemma's permission grants, don't give blanket access):

**Agent: `jd_parser`**
- Trigger: runs when a new `applications` row is created or `jd_text` is updated
- Reads: `jd_text` on the triggering row
- Writes: `jd_skills`, `jd_seniority` on the same row
- Behavior: Extract the required/preferred technical and soft skills as a clean comma-separated list, and infer the seniority level (Intern/Entry/Mid/Senior) from the JD language. Be specific — extract actual skill names mentioned in the JD, not generic categories.

**Agent: `resume_advisor`**
- Trigger: manual (called from the app UI when user clicks "Analyze fit" on a row)
- Reads: `jd_text`, `jd_skills` from the applications row; `full_resume_text`, `key_skills` from `resume_profile`
- Writes: `resume_suggestions` on the applications row
- Behavior: Compare the resume against the JD and produce SPECIFIC, ACTIONABLE suggestions — not generic advice. Format as a short bullet list: which exact resume bullets to reword and how, which skills/keywords from the JD are missing and where to add them, and which existing experience to emphasize more. Avoid vague statements like "tailor your resume to the role" — every suggestion must reference an actual JD requirement and an actual resume element.

**Agent: `outreach_drafter`**
- Trigger: manual (button in UI)
- Reads: `company`, `role`, `jd_text`, `source` from the applications row; `key_skills` from `resume_profile`
- Writes: `draft_message` on the applications row
- Behavior: Draft a short (under 120 words), specific outreach or follow-up message appropriate to the `source` (e.g. a LinkedIn connection note if source is LinkedIn, a referral-style note if source is Referral, a follow-up email if status is past "Applied"). Reference the specific role and one specific thing from the JD. No generic templates — must feel written for this exact company/role.

**Agent: `interview_prepper`**
- Trigger: automatic when `status` changes to "Interviewing" (this is your workflow-trigger story — Lemma workflows reacting to table state changes)
- Reads: `jd_text`, `jd_skills`, `jd_seniority` from the applications row; `full_resume_text`, `experience_summary` from `resume_profile`
- Writes: `interview_notes` on the applications row
- Behavior: Generate 6-8 likely interview questions based on the JD (mix of technical/role-specific and behavioral), each with a short note on how to angle the answer using something specific from my resume/experience. Keep it tight and scannable, not essay-length.

## Step 3 — Workflow
Create a Lemma workflow named `application_lifecycle` that:
- Triggers on `applications` table row create → runs `jd_parser`
- Triggers on `applications` table row update where `status` changes to "Interviewing" → runs `interview_prepper`
- (Resume advisor and outreach drafter stay as manual/on-demand agent calls triggered from the app, since those are user-initiated actions, not automatic state reactions — don't over-automate things the user wants control over)

## Step 4 — App (UI)
Build a single-page app deployed via `lemma apps deploy` (no-build HTML+JS using the Lemma TypeScript SDK, OR a small React app using the TS SDK — your choice, pick whichever is faster to ship correctly). The app needs:

1. **Main table view**: list of all applications as cards or rows — company, role, status (color-coded badge), priority, next_action_date. Sortable/filterable by status.
2. **Add application form**: company, role, jd_text (paste box), source, status, applied_date. On submit, creates the row (which auto-triggers `jd_parser` via the workflow).
3. **Row detail panel** (click a card to open): shows all fields, plus three buttons — "Analyze Resume Fit" (runs `resume_advisor`), "Draft Message" (runs `outreach_drafter`), and shows `interview_notes` automatically if present. Show `jd_skills` and `jd_seniority` as tags once parsed.
4. **Resume profile settings page**: one simple form to edit `resume_profile` (paste resume text, key skills, experience summary, target roles) — this is filled in once and read by all agents.
5. Keep the UI clean and functional over polished — judging explicitly says polish is optional, the core loop working end-to-end matters most.

Use the Lemma React hooks from the TypeScript SDK (`lemma-typescript/`, 25+ hooks available) if you go React; otherwise call the pod's REST API directly from vanilla JS in the HTML app.

## Step 5 — Test before showing me
Before telling me it's done, please:
1. Create 2-3 sample `applications` rows with real-looking JD text (use real public JDs from common roles like "Frontend Intern" or "Junior Product Manager" — paraphrase, don't paste copyrighted job postings verbatim)
2. Confirm `jd_parser` actually populates `jd_skills`/`jd_seniority`
3. Fill in a sample `resume_profile`
4. Run `resume_advisor` and `outreach_drafter` on one row and show me the actual output text so I can judge quality, not just "it ran without erroring"
5. Change one row's status to "Interviewing" and confirm `interview_prepper` fires automatically
6. Deploy the app and give me the live URL

## Constraints
- Bring-your-own-everything: use whatever LLM API key/login I already have configured in this environment for agent reasoning — don't ask me to pay for a new Lemma-hosted model unless nothing else is available.
- Keep agent prompts and table schemas in version-controlled files in this repo (pods are exportable as plain files — export the pod into this repo with `lemma pod export ./pod` once it's working, so I have everything backed up and can show the file structure as part of my submission writeup).
- Ask me before doing anything destructive (deleting tables/pods) or before spending real API credits at meaningful scale (e.g. don't loop-test an agent 50 times).
- If you hit a Lemma CLI/SDK error you can't resolve from the installed skills' docs, tell me exactly what failed rather than silently working around it with a non-Lemma stitched-together solution — the whole point of this build is using Lemma's primitives.
