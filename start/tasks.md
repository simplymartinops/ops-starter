# Tasks

Why this file exists: tasks live apart from facts. The engineering name is "separation of concerns": a fact stays true until it changes, while a task gets done and goes away. Keep them in one file and each buries the other.

How to use it:
- One task per line, in the formats shown below. Ids (T-001, T-002 ...) are never reused; the next task takes the next free number.
- Owner is the person's first name, an AI's name (claude, chatgpt, grok, gemini, local), or "any".
- An AI takes a task by adding to the end of its line: `· taken: {agent-name} {YYYY-MM-DD}`. An AI takes only tasks whose owner is its own name or "any". A task owned by the owner is for the owner.
- A task waiting on someone else moves to "Waiting on someone", with who and since when.
- When a task is done, tick it and move it to "Done" with the date and where the result is. Now and then, move old done tasks, unchanged, to archive/tasks-YYYY.md.
- The lines below are examples. Replace them with your real tasks.

## Open
- [ ] T-001 · {what} · owner: {owner} · added {YYYY-MM-DD} · due {YYYY-MM-DD or none}   (example of an open task)
- [ ] T-003 · {what} · owner: {claude} · added {YYYY-MM-DD} · due none · taken: {claude} {YYYY-MM-DD}   (example of a task an AI has taken)

## Waiting on someone
- [ ] T-004 · {what} · owner: {x} · waiting on {who} · since {YYYY-MM-DD}   (example of a waiting task)

## Done
- [x] T-002 · {what} · owner: {x} · added {YYYY-MM-DD} · due none · taken: {x} {YYYY-MM-DD} · done {YYYY-MM-DD} · result: handoff/{file name}   (example of a done task; or "result: in facts.md")
