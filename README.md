# AI Job Application Command Centre

Built for the **Gappy AI x Lemma SDK Hackathon** — a single place for students and grads to track job applications, parse job descriptions, get resume suggestions, draft recruiter messages, and prep for interviews.

## Live Demo

🔗 **[https://job-hq.apps.lemma.work](https://job-hq.apps.lemma.work)**

## Architecture

Built entirely on **Lemma** as the backend infrastructure layer — tables, agents, workflows, functions, permissions, and a deployed app, all as first-class Lemma primitives.

### Table Schema

**`applications`** — tracks all job applications
| Field | Type | Description |
|---|---|---|
| company | text | Company name |
| role | text | Job title |
| jd_text | long text | Pasted job description |
| jd_skills | text | Extracted skills (comma-separated) |
| jd_seniority | text | Intern/Entry/Mid/Senior |
| status_text | select | Saved/Applied/Interviewing/Offer/Rejected/Withdrawn |
| source | select | LinkedIn/Referral/Email/Company Portal/Other |
| applied_date | date | Application date |
| resume_suggestions | long text | AI-generated resume suggestions |
| draft_message | long text | AI-drafted outreach message |
| interview_notes | long text | AI-generated interview prep |
| priority_text | select | High/Medium/Low |
| next_action | text | Next action to take |
| next_action_date | date | When to take next action |

**`resume_profile`** — single-row user profile
| Field | Type | Description |
|---|---|---|
| full_resume_text | long text | Full resume content |
| key_skills | long text | Key skills (comma-separated) |
| experience_summary | long text | Experience summary |
| target_roles | text | Target role types |

### Agents

1. **`jd_parser`** — Auto-extracts skills and seniority from job descriptions on INSERT
2. **`resume_advisor`** — Compares resume against JD, generates 5-8 specific improvement suggestions
3. **`outreach_drafter`** — Drafts source-aware outreach messages (LinkedIn/Referral/Email)
4. **`interview_prepper`** — Generates 6-8 interview questions with answer angles from resume
5. **`job-hunt-agent`** — Main AI assistant that can act as any of the above agents

### Workflow

**`application_lifecycle`** — Routes table events to the correct agent:
- INSERT → `jd_parser` (auto-parses job description)
- UPDATE where status = "Interviewing" → `interview_prepper` (auto-generates prep notes)

### Functions

- `write_interview_notes` — Writes interview prep notes to applications table
- `write_resume_suggestions` — Writes resume suggestions to applications table
- `write_draft_message` — Writes draft message to applications table

## Key Features

1. **Dashboard** — Color-coded cards with status badges, priority strips, sortable/filterable
2. **Add Application** — Form with company, role, JD paste, source, status, priority
3. **Detail Panel** — Shows all fields + AI agent buttons (Analyze Resume Fit, Draft Message, Prep Interview)
4. **Resume Profile** — Settings page to edit base resume read by all agents
5. **Auto-trigger** — JD parser runs on insert, interview prep runs on status change
6. **AI Chat** — Built-in assistant for general job search questions

## Pod Bundle

The `pod-backup/job-hq/` directory contains the full Lemma pod bundle — the most concrete proof of real Lemma SDK usage:

```
pod-backup/job-hq/
├── agents/           # 5 agent definitions
├── apps/             # Deployed HTML app
├── functions/        # 3 write-back functions
├── schedules/        # 1 datastore schedule
├── tables/           # Table schemas
├── workflows/        # Application lifecycle workflow
└── pod.json          # Pod configuration
```

## Tech Stack

- **Backend**: Lemma SDK (tables, agents, workflows, functions, permissions)
- **Frontend**: Vanilla HTML/JS with Tailwind CSS
- **Auth**: SuperTokens (via Lemma)
- **AI**: Lemma agent runtime (default model)

## Getting Started

1. Visit [https://job-hq.apps.lemma.work](https://job-hq.apps.lemma.work)
2. Sign in with your Lemma account
3. Fill in your Resume Profile (Settings page)
4. Add your first application (click "+ Add")
5. Watch the JD parser auto-extract skills
6. Click application cards to access AI agents

## License

MIT
