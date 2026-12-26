# Getting started

You don't need to learn the skills. Ask Claude for the work in your own words, such as "write the PRD for guided intake" or "how did offline mode do?", and the right skill loads by itself. This page gets you set up in about 30 minutes and gives you a starter card for your role.

## 1. Install the packs for your role (5 minutes)

In Claude Code (terminal, desktop app or VS Code), add the marketplace once:

```
/plugin marketplace add kepita/product-management-skills
```

Then install the packs on your row:

| Role | Packs |
|---|---|
| Product Owner | `pm-foundations`, `pm-build`, `pm-launch` |
| Product Manager | `pm-foundations`, `pm-discovery`, `pm-build`, `pm-launch`, `pm-grow` |
| Lead PM, Head of Product | the PM packs plus `pm-strategy`, `pm-leadership`, `pm-run` and `pm-people` |
| VP Product, CPO | `pm-foundations`, `pm-strategy`, `pm-leadership`, `pm-run` and `pm-people`, plus `pm-grow` if you review launches |
| Anyone planning their next step | `pm-people`, for `career-coach` |

Install one line per pack, for example:

```
/plugin install pm-foundations@product-management-skills
/plugin install pm-build@product-management-skills
```

For the Claude apps (claude.ai, desktop, mobile), and for sharing the packs with a whole project, see [Install in the README](../README.md#install).

## 2. Create your product context (20 minutes)

Ask Claude:

> Set up the product context for [your product].

The `product-context` skill interviews you (product, customers, goals and metrics, teams, tools, glossary) and writes `product-context.md`. Every other skill reads it first, so this one step is what makes the rest useful for your product. Update it whenever something important changes: "update our product context: the North Star target is now 85%".

**Jira, Confluence and GitHub:** the skills can read them directly (read-only) once a token is set up; see [Connecting Jira, Confluence and GitHub](../README.md#connecting-jira-confluence-and-github). Until then, they work from exports and pasted pages.

## 3. Do one real piece of work this week

Pick something you have to deliver anyway, and run it through the skills from start to finish. Your starter card below suggests a chain. Review the output as you would a colleague's draft. Most people are convinced by the first output they can share with little editing.

Not sure where to start? Ask:

> Where does [initiative] stand, and what should I do next?

`pm-navigator` reads your files, works out the stage and the gaps, and gives you three next steps, each with the skill to use and a prompt you can paste. It also answers "which skill should I use for this?".

## 4. Three rules

1. **The skills read; you decide what's written.** They read Jira, Confluence and GitHub, and never change them. Anything to import or publish, such as a Jira CSV, is shown to you first.
2. **Review before you share.** Outputs are drafts. Facts come from your files and are cited; anything missing is marked `[TBD]`, not invented. Check those first.
3. **When a skill pushes back, read why.** If you ask for something that would mislead (vague acceptance criteria, a forecast built on an untested assumption, a board update that drops a missed date), the skill says so and offers an honest alternative. You can still decide; it records the decision as yours.

---

## Starter cards

Each card lists five prompts to try in your first weeks. Replace the brackets with your own names. The skill that will load is in parentheses, so you can recognize it, but you never need to name it.

### Product Owner

**First week:** story map, then stories, then the Jira import.

1. "Map the user journey for [feature] and propose the first release." (`story-mapping`)
2. "Write the stories for the first slice, with acceptance criteria, and give me a Jira CSV." (`user-stories`)
3. "Prepare sprint [n] planning from Jira and the team calendar." (`sprint-ceremonies`)
4. "Write the release notes for [version] for customers and admins, from Jira and GitHub." (`release-notes`)
5. "Write my weekly update for [stakeholders] from Jira." (`stakeholder-update`)

**Good looks like:** stories that a developer and a tester read the same way; a first release that completes the whole journey; an update that leads with the answer.

### Product Manager

**First week:** discovery plan, then research synthesis, then PRD, then tracking plan.

1. "Plan discovery for [problem]: what do we need to learn, and how?" (`discovery-plan`)
2. "Synthesize these interview notes into findings, with quotes." (`research-synthesis`)
3. "Write the PRD for [feature], reading the current behavior from the code." (`prd`)
4. "Define the analytics events for [feature] before the beta." (`tracking-plan`)
5. "How did [launch] do against what we promised?" (`post-launch-review`)

**Good looks like:** findings with evidence and pseudonymized quotes; a PRD with a baseline and target for every metric and non-goals stated; a review that reports missed targets as plainly as hits.

### Lead PM, Head of Product

**First month:** goals, then portfolio review, then annual plan.

1. "Set the goals and metrics for [product line] for next quarter." (`goals-and-metrics`)
2. "Which of our bets should we keep funding, change or stop?" (`portfolio-allocation`)
3. "Fit the team asks into our headcount and draft the plan." (`annual-planning`)
4. "Update our roadmap after the planning decisions, with a version sales can share." (`roadmap`)
5. "Across all our initiatives, what's missing before planning?" (`pm-navigator`)

**Good looks like:** every rating backed by evidence; a plan that fits the capacity you have, with a visible cut line; one named decider per decision.

### VP Product, CPO

**First month:** portfolio review, then financials, then the board section.

1. "Prepare the portfolio review for the exec team, within our approved headcount." (`portfolio-allocation`)
2. "How efficient is our growth? Unit economics for the board." (`product-financials`)
3. "Draft the product section for the next board meeting." (`board-and-exec-comms`)
4. "Prep me for the toughest questions the board could ask." (`board-and-exec-comms`)
5. "Do the product and technology due diligence on [company] from their data room." (`product-due-diligence`)

**Good looks like:** the answer and the asks on the first page; last meeting's commitments each with a status; bad news stated plainly with the plan.

---

## What's available

[The skill map](../skills/pm-navigator/references/skill-map.md) lists all 52 planned skills, what each is for, and which are available now. It's generated from the catalog, so it's always current.

## Practise first

The [workshop kit](workshop/README.md) runs a 60-minute session on Kestrel, the fictional company the skills are tested on: real-looking Jira, Confluence, interviews and analytics, with nothing confidential. It's a safe way to try the skills as a team before using them on your own work.

## Feedback

Tell the maintainer what worked and what didn't, ideally with the prompt and the output. A skill improves fastest from a real case where it got something wrong.
