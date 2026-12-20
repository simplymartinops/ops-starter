---
name: tasks
description: "Keep the shared task list (tasks.md) true: read it at the start, record decisions as they are made, tick with evidence, add what came up, and share work between several AIs without clashes."
---

# Tasks

One list for the business and every AI that works on it: `tasks.md` in the business folder. Facts live in `facts.md`; tasks are never copied into facts, and a fact that arrives as a task is also recorded in `facts.md`. If your AI can't read and write files, it asks you to paste the file and gives back the changed lines.

## The file
Sections in this order: `## Open`, `## Waiting on someone`, `## Done`. One task per line:
- [ ] T-001 · what · owner: <a person's first name|owner|claude|chatgpt|grok|gemini|local|any> · added YYYY-MM-DD · due YYYY-MM-DD or none

Waiting: `- [ ] T-004 · what · owner: x · waiting on <who> · since YYYY-MM-DD`
Done: the whole line moves to Done, `[ ]` becomes `[x]`, everything on it stays (the taken mark too), and `· done YYYY-MM-DD · result: handoff/<file>` (or `result: in facts.md`) is added at the end.
Ids are never reused: the next task takes the next free number. Every line has an owner. A person is written as their first name from facts.md "People and roles"; `owner` means the business owner and is used only where no first name is recorded, so one tasks.md never holds both. If you can't tell whose a new task is, name the most likely owner and add `· <the owner's first name> to check` (AGENTS.md section 4).

## At the start of a session
1. Read the Open and Waiting sections only. Do not read Done unless the work needs it.
2. Say first what has waited on the owner longest (oldest first; anything over two working days). Then what has a due date, soonest first. Then what waits on other people.
3. A waiting item with no "since" date is marked {CONFIRM} and the owner is asked for the date. Age is always counted from the recorded date.
4. "What's on my list?" means only the lines owned by the owner (their first name, or `owner`).

## During the session
Record a decision the day it is made, as a task or in `facts.md`, not at the end. A decision that retires a term, document or route means a quick look through the list for lines that now no longer apply; list them for the owner rather than deleting them.

## At the end of a session
1. **Tick what finished, with evidence** (a read-back, a test, a checksum, a sent message the owner confirmed). Move the line to Done with the date and its result.
2. **Add what came up**, with the next free id, an owner on every line, and a due date or "none". Carry an old task forward with its original wording.
3. A waiting item carries who it waits on and since when.
4. Keep the list true to `facts.md`; a value the facts do not state is {CONFIRM}.
5. Say what changed in a few lines.

## Lessons
- A small process fix to the AI's own working files (a step, a check, a wording that saves steps) is written in place and listed for the owner at the end; the owner can undo it.
- A lesson that touches what needs the owner's yes, a price or term, legal or policy text, or anything customers or the public see becomes a task "Proposed: <lesson>" owned by the owner (their first name). Its detail says where it came from (the failure, named), how sure it is, and the file and section it would change. Nothing proposed is adopted until the owner says yes; then the task is renamed "Adopted: ..." and the change is made.
- A one-off mistake is fixed, not turned into a rule. A job done the same way more than twice is proposed as a saved routine.

## Real deadlines
A deadline that matters by law, contract or money goes on the list with its due date and is also put in the owner's own calendar or reminders, by the owner. The AI says so: "Please add <title> for <date> to your calendar." It never invents a date that is not in the list or the facts. For the rule itself, check with the official source (the office that made it) or a professional you trust.

## Sharing work between AIs
- An AI takes only tasks owned by its own name or by "any". A task owned by a person's first name (or `owner`) is for that person.
- Before starting, it adds `· taken: <agent-name> YYYY-MM-DD` to the end of the line. If the line already says taken, it does not touch it: two AIs never take the same task.
- It leaves the result in `handoff/`, named `YYYY-MM-DD_<agent-name>_<task-id>.md`, with these parts: a heading `# T-007 · <task text>`, then Agent, Date, Status (done | needs the owner's yes | blocked), then `## Result`, `## Needs the owner's yes` (each action named exactly, or "nothing"), `## Notes for the next AI`.
- It then moves the line to Done with `result: handoff/<file>`. If the handoff needs the owner's yes, it also adds a new line owned by the owner (their first name): `Yes or no: <the exact action> (see handoff/<file>)`.
- If the line changed since it was read (another AI or the owner edited it), it does not overwrite. It reports the conflict to the owner and waits.
- Anything that needs the owner's yes (see `rules.md`) is stopped at and named, not done.

## Never
- Never give a task an owner-less line, reuse an id, or tick without evidence.
- Never state a price or a legal conclusion in a task; mark it {CONFIRM}.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
