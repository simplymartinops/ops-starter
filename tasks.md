# Tasks

Why this file exists: tasks live apart from facts. The engineering name is "separation of concerns": a fact stays true until it changes, while a task gets done and goes away. Keep them in one file and each buries the other.

How to use it:
- One task per line, in this format: `- [ ] {what} · {who} · added {date} · due {date, or "none"}`. Any separator works instead of the dot, as long as you use the same one every time.
- Replace the example lines below with your real tasks, or delete them if you have none yet.
- A task waiting on someone else moves to "Waiting on someone", with who and since when.
- When a task is done, tick it and move it to "Done" with the date. Clear out old done tasks now and then.

## Open
- [ ] {what} · {who} · added {date} · due {date}

## Waiting on someone
- [ ] {what} · waiting on {who} · since {date}

## Done
- [x] {what} · done {date}
