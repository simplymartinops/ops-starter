# Lessons

Example: Fennel & Pail Home Cleaning, a made-up home-cleaning company. Every name and fact here is invented.

Why this file exists: a mistake you write down and fix once is less likely to happen again. The engineering name is "blameless post-incident review": you look at what in the process let the mistake through, not at who made it.

## 2026-06-18: Two crews sent to one home
- What happened: both crews arrived at the same home on a Thursday; another home went uncleaned.
- Why it happened (the process, not the person): a swap of two visits was agreed by text and the rota file was never updated.
- What we changed: the rota in the booking app is the only home for who goes where. A swap isn't real until it is changed there, and the crew leads see it on Thursday's rota.
- Where the change lives: this lesson; the Thursday rota step in plans/.

## 2026-09-24: Supplies ran out mid-week
- What happened: Crew B ran out of floor cleaner on a Wednesday and lost half a day.
- Why it happened (the process, not the person): the order day was every second Monday, but nobody counted stock before it.
- What we changed: each crew lead counts stock on the Friday before an order Monday and writes the low items into the task list.
- Where the change lives: tasks.md, the supply count task; facts.md, "Cleaning products".
