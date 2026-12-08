# Tasks

Example: Little Ember Bakehouse, a made-up bakery. Every name and fact here is invented.

Why this file exists: tasks live apart from facts. The engineering name is "separation of concerns": a fact stays true until it changes, while a task gets done and goes away. Keep them in one file and each buries the other.

Format (see the root AGENTS.md, section 4): `- [ ] T-001 · {what} · owner: {Nell, Theo, Priya, claude, chatgpt or any} · added {date} · due {date, or "none"}`

## Open
- [ ] T-004 · Plan the December seasonal pastry · owner: Nell · added 2026-11-20 · due 2026-11-28
- [ ] T-005 · Order holiday cake boxes · owner: Nell · added 2026-11-22 · due 2026-12-01
- [ ] T-006 · Update the website hours for the holiday week · owner: Nell · added 2026-11-25 · due 2026-12-15
- [ ] T-009 · Draft three ideas for the January seasonal pastry · owner: chatgpt · added 2026-11-26 · due 2026-12-10
- [ ] T-010 · Draft the holiday-week hours post for Nell to check · owner: any · added 2026-11-26 · due 2026-12-12

## Waiting on someone
- [ ] T-007 · Price list for next year's flour · owner: Nell · waiting on Hollowmere Mill · since 2026-11-18
- [ ] T-008 · New standing order for the second café · owner: Nell · waiting on the café's manager · since 2026-11-24

## Done
- [x] T-001 · Fix the oven door seal · owner: Theo · added 2026-11-19 · due none · done 2026-11-19
- [x] T-002 · Post November's seasonal pastry · owner: Nell · added 2026-11-01 · due none · done 2026-11-01
- [x] T-003 · Draft the cake-confirmation message from the 2026-05-16 lesson · owner: claude · added 2026-11-21 · due none · done 2026-11-21 · result: handoff/2026-11-21_claude_T-003.md
