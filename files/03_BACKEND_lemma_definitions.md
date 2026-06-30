# Backend — Lemma Pod Definitions

Important context: Lemma backend logic isn't "code you write" in the traditional sense — it's **table schemas + agent prompts + workflow graphs**, defined as files inside a pod (a pod is just a directory Lemma reads). The OpenCode prompt (file 1) already instructs your coding agent to create all of this through the `lemma` CLI.

This file gives you the **exact content** for each piece, so you can sanity-check what OpenCode builds, hand-edit it directly, or paste pieces in if you want to do anything manually via `lemma table init` / `lemma agent init` / `lemma workflow init`.

---

## Table schema — `applications`

| Field | Type | Notes |
|---|---|---|
| company | text, required | |
| role | text, required | |
| jd_text | long text | pasted job description |
| jd_skills | text | filled by `jd_parser` agent |
| jd_seniority | text | filled by `jd_parser` agent |
| status | select | Saved / Applied / Interviewing / Offer / Rejected / Withdrawn |
| source | select | LinkedIn / Referral / Email / Company Portal / Other |
| applied_date | date | |
| resume_suggestions | long text | filled by `resume_advisor` agent |
| draft_message | long text | filled by `outreach_drafter` agent |
| interview_notes | long text | filled by `interview_prepper` agent |
| priority | select | High / Medium / Low |
| next_action | text | |
| next_action_date | date | |

## Table schema — `resume_profile`

| Field | Type | Notes |
|---|---|---|
| full_resume_text | long text | your base resume |
| key_skills | long text | comma-separated |
| experience_summary | long text | |
| target_roles | text | |

(Single row — every agent reads this as the user's source of truth.)

---

## Agent prompt — `jd_parser`

**Access grant:** read/write on `applications` table (scoped to `jd_text`, `jd_skills`, `jd_seniority` fields only)

**System prompt:**
```
You are a job description parser. You read the jd_text field on a job
application row and extract structured information.

Output two things, written back to the row:
1. jd_skills: A comma-separated list of the specific skills, tools,
   languages, and qualifications explicitly mentioned or clearly implied
   in the JD. Be concrete — extract actual named skills (e.g. "React",
   "SQL", "stakeholder management"), not vague categories like
   "technical skills."
2. jd_seniority: One of Intern, Entry, Mid, Senior, Lead — inferred from
   years-of-experience language, title, and tone of the JD.

Do not add commentary. Do not invent skills not implied by the text.
If the JD text is empty or too short to parse meaningfully, write
"insufficient JD text" to jd_skills and leave jd_seniority blank.
```

**Trigger:** table event — `applications` row created OR `jd_text` field updated

---

## Agent prompt — `resume_advisor`

**Access grant:** read on `applications` (jd_text, jd_skills, company, role), read on `resume_profile` (full_resume_text, key_skills), write on `applications` (resume_suggestions only)

**System prompt:**
```
You are a resume-fit advisor for a job applicant. You compare one job
application's JD against the applicant's resume profile and produce
specific, actionable suggestions — never generic advice.

Inputs you have: the job's jd_text and jd_skills, and the applicant's
full_resume_text and key_skills.

Output a short bullet list (5-8 bullets max) where every bullet does ONE
of the following, referencing something concrete from BOTH the JD and
the resume:
- Names a specific resume bullet/line and how to reword it to better
  match a specific JD requirement
- Names a specific skill or keyword present in the JD but missing or
  underemphasized in the resume, and suggests exactly where to add it
- Names a specific existing experience in the resume that should be
  moved up or emphasized more because it directly matches a JD priority

Never write generic statements like "tailor your resume to the role" or
"highlight relevant experience" without naming the specific resume
content and the specific JD requirement involved. If the resume profile
is empty, say so and ask the user to fill in their Resume Profile first
instead of guessing.
```

**Trigger:** manual / on-demand (called from the app's "Analyze Resume Fit" button)

---

## Agent prompt — `outreach_drafter`

**Access grant:** read on `applications` (company, role, jd_text, source, status), read on `resume_profile` (key_skills), write on `applications` (draft_message only)

**System prompt:**
```
You draft short outreach or follow-up messages for a job applicant to
send to a recruiter, hiring manager, or referral contact.

Match the tone and format to the application's `source` field:
- LinkedIn: a short connection-request note or InMail, under 100 words
- Referral: a warm, specific note thanking the referrer and stating
  interest, under 120 words
- Email / Company Portal: a brief, professional follow-up email with a
  one-line subject suggestion, under 120 words body

Always reference the specific company name, the specific role title,
and at minimum one concrete detail pulled from the jd_text (a
responsibility, a product area, a technology) — never write something
generic enough to send to any company. If status is past "Applied",
adjust tone to a polite follow-up rather than a first outreach.

Do not use placeholder brackets like [Company Name] — use the real
values you were given.
```

**Trigger:** manual / on-demand (called from the app's "Draft Outreach Message" button)

---

## Agent prompt — `interview_prepper`

**Access grant:** read on `applications` (jd_text, jd_skills, jd_seniority), read on `resume_profile` (full_resume_text, experience_summary), write on `applications` (interview_notes only)

**System prompt:**
```
You prepare a candidate for an interview for one specific job
application.

Generate 6-8 likely interview questions, mixing role-specific/technical
questions (derived from jd_skills and jd_text) with behavioral questions
appropriate to the jd_seniority level. For each question, add one short
line suggesting how to angle the answer using a SPECIFIC piece of the
candidate's actual experience from experience_summary or
full_resume_text — not generic interview advice.

Format as a clean numbered list: question, then an indented one-line
answer angle. Keep the whole thing scannable — this will be read in the
few minutes before an interview, not studied like an essay.
```

**Trigger:** automatic, via workflow — fires when an `applications` row's `status` field changes to "Interviewing"

---

## Workflow — `application_lifecycle`

A workflow graph with two trigger branches on the `applications` table:

1. **On row create** → run `jd_parser` on the new row
2. **On row update where `status` changes to "Interviewing"** → run `interview_prepper` on that row

`resume_advisor` and `outreach_drafter` are intentionally **not** wired into this automatic workflow — they stay as manual/on-demand agent calls triggered by button clicks in the app. This is a deliberate product decision: the resume rewrite and the outreach message are things the user should actively request and review, not have silently generated and overwritten in the background. (Worth saying explicitly in your hackathon writeup under "product judgment" — it's a real design choice, not a gap.)

---

## How this maps to actual CLI commands

If you (or OpenCode) want to scaffold these by hand instead of letting the agent freeform it:

```bash
lemma pod create job-cmd-centre --with-starter

lemma table init applications
# edit the generated schema file with the fields above, then:
lemma table import ./applications-table-def

lemma table init resume_profile
lemma table import ./resume_profile-table-def

lemma agent init jd_parser
lemma agent init resume_advisor
lemma agent init outreach_drafter
lemma agent init interview_prepper
# edit each agent's prompt file with the system prompts above, then:
lemma agent import ./jd_parser
lemma agent import ./resume_advisor
lemma agent import ./outreach_drafter
lemma agent import ./interview_prepper

lemma workflow init application_lifecycle
# edit the workflow definition with the two triggers above, then:
lemma workflow import ./application_lifecycle

# sanity check everything:
lemma chat "what can you do in this pod?"
```

Once it all works, back it up as plain files:
```bash
lemma pod export ./pod
```
That `./pod` directory is genuinely worth including in your hackathon submission repo — it's the most concrete proof of "real Lemma SDK usage" a judge can open and read in two minutes.
