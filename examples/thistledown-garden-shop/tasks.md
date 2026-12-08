# Tasks

Example: Thistledown Garden Shop, a made-up garden shop in the made-up town of Quillmere. Every name and fact here is invented.

Why this file exists: tasks live apart from facts. A fact stays true until it changes, while a task gets done and goes away.

Format: `- [ ] T-001 · <what> · owner: <owner|claude|chatgpt|local|any|a first name> · added YYYY-MM-DD · due YYYY-MM-DD or none`
An AI takes a task by adding `· taken: <agent-name> YYYY-MM-DD`. An AI takes only tasks owned by its own name or "any". Ids are never reused.

## Open
- [ ] T-003 · Draft the winter wreath-making workshop announcement for the website · owner: claude · added 2026-12-01 · due 2026-12-10
- [ ] T-004 · Count the gift tools on the shelf and note what to reorder · owner: Jun · added 2026-12-02 · due 2026-12-12
- [ ] T-005 · Update the seed-packet descriptions for the spring catalogue · owner: chatgpt · added 2026-12-03 · due 2026-12-20
- [ ] T-006 · Put up the holiday opening-hours sign in the window · owner: Marisol · added 2026-12-04 · due 2026-12-18
- [ ] T-007 · Tidy the plant-health tag folder and list tags missing from invoices · owner: any · added 2026-12-05 · due none
- [ ] T-009 · Draft the January seed order from the autumn stock summary · owner: chatgpt · added 2026-12-07 · due 2026-12-22

## Waiting on someone
- [ ] T-008 · Spring 2027 delivery dates and the plant list · owner: Marisol · waiting on Brindle Hollow Nursery · since 2026-11-20

## Done
- [x] T-001 · Write the autumn stock summary (ordered, sold, left over) · owner: claude · added 2026-11-30 · due none · done 2026-11-30 · result: handoff/2026-11-30_claude_T-001.md
- [x] T-002 · Plan and publish the new winter opening hours on the website · owner: claude · added 2026-11-01 · due none · done 2026-11-01 · result: plans/2026-11-01-winter-hours.md
