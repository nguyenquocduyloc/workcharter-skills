---
name: plan-work
description: Writes down a piece of work so that another session can go on with it, and orders the steps when that is unclear. Use when work outlives this session, passes through several agents, waits in an inbox, or the user wants it tracked or planned.
---
# Plan work

**Goal:** somebody who saw nothing of this session can go on with the work and tell when it is done. The limits in the project's `AGENTS.md` (optional integration: project-rules) hold here too. The rest of this page is a suggestion.

A change that you finish now needs no item and no plan, unless the user wants it tracked. A decision that only the user can make is a question, not an item: ask it.

## Where it goes
Use the first that fits, and tell the user where it is:
1. The place the user names, or the one where the project already keeps its open work.
2. The project's own tool: `python3 tools/new_item.py <slug> --title "<title>"` (optional integration: work-tracker). States and commands: `agents/protocols/lifecycle.md` (optional integration: work-tracker).
3. One new Markdown file in the working folder, named after the work, such as **plan-export-to-csv.md**. Never write over a file that is there.
4. No file wanted or possible: the same text in the chat.

## Write the item
1. Look whether the work is already there: in that place, and in the project's pages and decisions, such as `work/ACTIVE.md` (optional integration: work-tracker) and `docs/INDEX.md` (optional integration: project-docs).
2. Fill it from the user's request:
   - **Goal:** the result, not the activity.
   - **Done when:** things somebody else can see or run. For speed, looks or data, name the command or the page that shows it.
   - **Not part of it:** what you leave out on purpose, and what the user forbade.
   - **Worst case:** what a mistake could cost. This decides who checks the change later.
3. At the top: the state (`todo`, `doing` or `done`), the next step, and who has it. No passwords or private data.

## Add a plan only when it helps
The order is unclear, parts wait for each other, or something could go badly wrong? Then add a section "Plan" to the item:
- the way you chose, and the files or parts it touches;
- the steps in order, each with a check that shows it worked, and which of them can run at the same time;
- what could make the plan wrong, and how you will notice it early. Try the most uncertain step first.

No plan needed, or the plan is written: start building, if the user asked for more than the plan.

## Other cases
- **The request can mean two different things:** ask about that part when a wrong guess is hard to undo or the user chose to be asked more. Else write down which one you took. Plan the rest.
- **Three or more parts need coordinating:** go on with the skill `orchestrate-work` (optional integration: orchestrate-work), or give each part its own steps and "Done when".
- **The plan turns out wrong:** change it in the item and say why in one line. It binds nobody.
- **A step deletes, publishes, costs money or needs access:** write the question down now, not when the work stops there.
