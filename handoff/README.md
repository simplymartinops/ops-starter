# handoff/

Where any AI leaves finished work for the owner and the other AIs. The rules are in AGENTS.md, section 4.

File name: `YYYY-MM-DD_<agent>_<task-id>.md`, for example `2026-12-08_chatgpt_T-007.md`.

Each file says the task, the agent, the date and its status (done, needs the owner's yes, or blocked), then the result, what needs the owner's yes, and notes for the next AI. A handoff never counts as a yes.

For a single business kept at this folder's root, handoffs go here. In examples/, each business has its own handoff/.
