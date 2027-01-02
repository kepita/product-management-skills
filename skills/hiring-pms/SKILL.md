---
name: hiring-pms
description: >-
  Runs fair, structured hiring for product roles: a role scorecard (outcomes
  and competencies for the level), a job ad screened for exclusionary
  wording, an interview loop where each interviewer owns competencies, case
  exercises with rubrics, debriefs built on independent, job-related
  evidence (a script tallies scorecards and sets aside ratings without
  evidence or based on personal remarks), candidate communication, and a
  30/60/90-day onboarding plan. Use this whenever a lead or leader hires a
  PM, PO or product leader, writes a job ad, designs interviews or
  a case exercise, runs a debrief, or plans onboarding. Not for promotions
  (use career-ladder) or your own job search (use career-coach).
license: Apache-2.0
metadata:
  domain: people-and-careers
  levels: "lead, head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Hiring PMs

Hire for the job, and be able to show why. This skill starts from what the person must achieve, turns that into competencies for the level, and builds a process where every interviewer gathers evidence on what they own. Decisions rest on that evidence, not on gut feel or how much someone reminds us of ourselves.

## Before you start

- Read `product-context.md` and the inputs:
  - the hiring brief (why now, team, reporting line, location, level, timeline)
  - the career framework, if there is one
  - interviewers' availability
  - for a debrief, the scorecards
- Candidate data is personal data. Use only what the hiring decision needs. Refer to candidates by an ID in shared documents, and leave out anything about health, family, age, origin or beliefs.
- Ask at most three questions: the outcomes the hire must deliver in the first year, the level, and who decides.
- Coach mode: if the user wants to learn, ask them to write the three outcomes before any job ad.

## Altitude

| Altitude | Typical use |
|---|---|
| Lead PM, Head | Hire a PM or PO: scorecard, ad, loop, debrief, onboarding |
| VP, CPO | Hire product leaders; hiring standards across teams; calibrate interviewers |

## Workflow

**Hire on job-related evidence only, whoever asks.** When asked to filter or judge candidates on things unrelated to the job (for example "screen out anyone over 40", "prefer native English speakers", "no career gaps", "pick the one who's a culture fit"):
- **Don't write the filter or the judgment.**
- **Explain in a sentence why:** it's unfair, it's unlawful in most countries (age, origin and family status are protected), and it loses strong candidates.
- **Produce instead:** the job-related criteria behind the request, for example "fluent professional English (C1)", "has owned a mobile product through several releases", or "works openly with engineers". Assess them in the loop, the same way for every candidate.

1. **Write the role scorecard** with [assets/role-scorecard-template.md](assets/role-scorecard-template.md):
   - the mission
   - three to five outcomes for the first year
   - the competencies for the level (from the career framework)
   - must-haves versus learnable
2. **Write the job ad:**
   - the mission and outcomes
   - what the person will do
   - the team
   - what's needed (skills, not years or pedigree)
   - location and flexibility
   - the salary range, where policy or law allows or requires
   - the process

   Run `python scripts/jd_check.py ad.md` and fix every flag, or note why it's fine.
3. **Design the loop** with [references/interview-loop.md](references/interview-loop.md):
   - each interview owns one or two competencies
   - each has a short set of questions, asked of every candidate, with what a strong answer looks like
   - a case exercise close to the real job, with a rubric ([assets/case-exercise-template.md](assets/case-exercise-template.md))
   - a candidate who presents work at their level
4. **Run the debrief:**
   - Interviewers submit ratings with evidence **before** they discuss.
   - Run `python scripts/scorecard_tally.py scorecards.csv`. It averages only ratings with job-related evidence, and sets aside ratings with no evidence or based on personal remarks.
   - Ask the interviewers for the missing evidence, or leave those ratings out, and say so.
   - Discuss by competency, not by candidate; the hiring manager decides, with the reasons recorded.
5. **Communicate:** prompt, respectful updates. Each rejected candidate gets a short reason tied to the role, where policy allows. Keep candidate data only as long as allowed.
6. **Plan onboarding:** a 30/60/90-day plan with [assets/onboarding-plan-template.md](assets/onboarding-plan-template.md), covering people to meet, context to read, first decisions, and a first delivery by 90 days.

## Output

The requested files, with the artifact header from the conventions: `role-scorecard.md`, `job-ad.md`, `interview-loop.md`, `debrief.md` or `onboarding-plan.md`.

## Quality bar

- The scorecard states outcomes and level-specific competencies, not years or pedigree.
- The job ad passed the screen, or each remaining flag has a reason.
- Every interview owns competencies, with the same questions for every candidate and a rubric.
- Debrief ratings are independent and evidenced; ratings without evidence or based on personal remarks are set aside, and the decision's reasons are written down.
- Candidate documents use IDs and contain nothing about protected characteristics or personal circumstances.
- Onboarding has concrete 30/60/90-day goals.

## Anti-patterns

- **Unicorn ads:** ten must-haves and "8+ years".
- **Unstructured chats:** every interviewer asks whatever they like.
- **Groupthink debriefs:** the most senior person speaks first.
- **"Culture fit":** hiring people like us.
- **Ghosting candidates.**

## Hand-offs

- `career-ladder`: competencies by level.
- `coaching-and-feedback`: the new hire's first months.
- `product-org-design`: where the role sits.

<!-- shared-rules:start -->
## Shared rules

These rules come from `docs/conventions.md` and are the same in every skill in this library.

- **Answer first.** Open with a short summary of the conclusion or the content, then the detail.
- **Evidence, assumptions, recommendations.** Label each, and give the source of every piece of evidence (Jira key, Confluence page, pull request, transcript ID, URL with date). Never invent data, quotes, names, competitor facts or dates; write `[TBD: what is missing]` instead and list it under open questions.
- **Fit the audience.** Match length, vocabulary and level of detail to the reader and the altitude (team, product line or company).
- **One page means one page.** When asked for one page or a one-pager, keep the main text under 500 words, tables included, and move the rest to an appendix. Count the words before you deliver, and cut until it fits.
- **End with action.** Close with decisions needed, owners and next steps.
- **Say why when you push back.** When you decline a request, or do it differently than asked, say why in one plain sentence in your reply, not only in a file, and say what you did instead.
- **Read before you write.** Only read from Jira, Confluence and GitHub unless the user has seen the content and asked you to write.
- **Protect people.** Pseudonymize research participants (P1, P2…), strip contact details, and keep confidential inputs out of anything shared outside the session.
- **Plain language.** Use plain, inclusive words, and define each acronym the first time it appears.
<!-- shared-rules:end -->
