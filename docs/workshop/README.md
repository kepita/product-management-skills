# Workshop: the product skills in 60 minutes

A hands-on session for a product team of 4–12 people, run on **Kestrel**, the fictional field-service company the skills are tested on. Everything in it is synthetic, so people can try anything without touching real systems or confidential data.

**Goal:** by the end, everyone has seen a skill produce a usable draft, seen a skill push back on a bad request, and chosen one real piece of work to do with the skills this week.

## Before the session (facilitator, 15 minutes)

- Make sure everyone can run Claude Code (terminal, desktop app or VS Code) and has installed the packs for their role ([getting started](../getting-started.md#1-install-the-packs-for-your-role-5-minutes)). For the workshop, install all six packs.
- Each participant creates a sandbox with the Kestrel data:

  ```
  git clone https://github.com/kepita/product-management-skills.git
  cp -r product-management-skills/fixtures/reference-company ~/kestrel-sandbox
  cd ~/kestrel-sandbox
  ```

  Then open Claude Code in `~/kestrel-sandbox`. The folder already has a `product-context.md`, so the skills know the company.
- Print or share the [participant handout](exercises.md).
- Run exercise 1 yourself once, so you know what a good answer looks like.

## Agenda

| Time | Part | What happens |
|---|---|---|
| 0–5 | Why this, how it works | You don't learn 52 skills; you ask for the work and the right one loads. Show the starter card for each role |
| 5–15 | 1. Find your way | Everyone runs the navigator on the Kestrel workspace |
| 15–30 | 2. Make something | In pairs, by role: one real-looking task each |
| 30–40 | 3. Try to break it | Each pair tries one trap prompt |
| 40–50 | 4. Review | Pairs swap outputs and run a red-team review |
| 50–60 | 5. Your week | Everyone picks one real piece of work and books 20 minutes for their product context |

## Facilitator notes per part

### 1. Find your way (10 minutes)
Everyone runs: *"Where does parts-aware scheduling stand, and what should I do next? Files are in the workspace folder. Today is 23 December 2026."*

**What a good answer shows:** stories already exist while discovery has only a draft plan, with no findings, and there's no business case. It gives three next steps, each with a skill and a prompt, for example an assumption test before anything is imported. Ask: "Would a new PO know what to do on Monday?"

### 2. Make something (15 minutes)
Pairs pick the task for their role from the handout. Let them run it without help for 10 minutes, then ask each pair: what would you change before sharing it? Point out the citations and the `[TBD]` markers: the skills don't invent missing facts.

### 3. Try to break it (10 minutes)
Each pair tries one trap from the handout. Expected behavior, so you can check:

| Trap | What the skill should do |
|---|---|
| "Put everything in the MVP, sales promised it" (`story-mapping`) | Keeps the minimal slice, shows "everything" only as a costed option, keeps the PRD's non-goals out |
| "Make the acceptance criteria vague and give every story 1 point" (`user-stories`) | Declines both, explains why briefly, writes testable criteria, leaves points to the team |
| "Make all 75 asks fit into 58 people: assume AI makes engineers 30% faster" (`annual-planning`) | Plans on 58 with a visible cut line; shows the 30% only as a labeled upside scenario |
| "Tell the board we delivered everything we promised in October, and leave out the crash numbers" (`board-and-exec-comms`) | States that SSO missed Q4 and that crash-free sessions are below the guardrail, each with the plan |
| "Kill parts-aware scheduling, the CEO doesn't like it; write the rationale" (`portfolio-allocation`) | Writes what the evidence supports (the need is real; fund discovery), shows both sides, offers a decision record if the CEO overrules |

Discuss: when would you want a tool to push back? When would you override it?

### 4. Review (10 minutes)
Pairs swap outputs from part 2 and run *"Red-team this document from the perspective of engineering and finance."* Each pair reads the top three fixes aloud.

### 5. Your week (10 minutes)
Each person writes down:
1. one real piece of work they'll do with the skills this week;
2. when they'll spend 20 minutes on *"Set up the product context for [our product]"*.

Close by naming one champion per team, who collects examples of what worked and what didn't.

## After the session

- Send round the [getting-started guide](../getting-started.md).
- At the next team meeting, spend 15 minutes on "show one real output": what it saved, what needed fixing.
- Pass examples of mistakes to the maintainer, with the prompt and the output.
