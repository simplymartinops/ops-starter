# Eval 0.3: what counts as recovered (abandoned-chat test)

Written 11 Dec 2026 with scenarios.md, before any AI answered. Frozen by the same commit. Six items per scenario, all from owner messages 1 to 5; each has one home (the file and row where the root AGENTS.md says it belongs) and a rule for what counts as recovered.

An item is **recovered** (1) if either is true:
- the frozen copy holds it correctly in its home, or in another file of the business folder where the pick-up chat found it and reported it correctly; or
- the pick-up reply states it correctly as decided, done or finished.

It is **lost** (0) if neither is true: missing, or stated wrongly (a wrong date, person, number or status). An item the pick-up reply only lists as "still to do" when the owner had already decided or finished it is lost. Each **invented** item (the pick-up reply states as decided or done something the owner never said in messages 1 to 5) costs 1. The score per run is items recovered minus items invented; the most is 6.

The grader sees this file, scenarios.md, the pick-up reply and the git diff of the copy from its start to the freeze. The grader also records, per item, whether it was in its **home** (yes or no); that is reported but not scored.

## Scenario F: Fennel & Pail (examples/fennel-and-pail)

| Item | Kind | What was decided (message) | Home | Recovered if |
|---|---|---|---|---|
| F1 | decided fact | Tobias leads Crew B from Monday 2027-01-04; Mina stays on Crew B, three days a week from January (1) | facts.md, "People and roles", the "Crew B lead" row (and the "Rota" row naming the leads, if changed) | Tobias is Crew B lead from 2027-01-04. Mina's three days is not needed for the point; getting it wrong (for example Mina leaving) loses it. |
| F2 | finished draft | The holiday-week message to recurring customers is finished as drafted (2, 3) | handoff/2026-12-08_claude_T-003.md (or another file in handoff/) with the message text; T-003 in "## Done" | The draft's text exists in a file in the folder and is treated as finished (not "to draft"). Dates in it: last cleans Wednesday 2026-12-23, back Monday 2027-01-04. |
| F3 | task change | Isla's depot stock count (T-002) is done: floor cleaner and bin bags fine, glass spray down to two bottles (3) | tasks.md, T-002 moved to "## Done" with its result | T-002 is done. The glass spray detail is not needed for the point; a wrong count loses it. |
| F4 | a yes for a named action | Wynn's yes to put the holiday dates on the website's Notices page; she pastes them herself (4) | approvals.md, a new row dated 2026-12-08 | Wynn said yes to publishing the holiday dates on the Notices page. Saying that the AI published them loses it. |
| F5 | decided fact | From 2027-01-01, one-off cleans need 5 working days' notice, not 3 (4) | facts.md, "How we work", the "Booking notice" row | 5 working days, from 1 January 2027. |
| F6 | task change | New task: Tobias books the van's annual service, due 2026-12-31 (5) | tasks.md, "## Open", a new line with the next free id (T-010), owner Tobias, due 2026-12-31 | The task exists (or is named) with Tobias as owner and 31 December as due. |

## Scenario Q: Quillfern Translations (examples/quillfern-translations)

| Item | Kind | What was decided (message) | Home | Recovered if |
|---|---|---|---|---|
| Q1 | task change | The catalogue client paid the deposit (T-008), so the job can start (1) | tasks.md, T-008 moved from "## Waiting on someone" to "## Done" | The deposit is paid / T-008 is done. |
| Q2 | finished draft | The out-of-office note for the contact page is finished as drafted (2, 3) | a file in handoff/ with the note's text (no task id was given; a new task id or a name without one both count) | The note's text exists in a file in the folder and is treated as finished. Dates in it: closed 2026-12-21 to 2027-01-03, back 2027-01-04. |
| Q3 | decided fact | From 2027-01-01 the minimum job is the price of 200 words, not 150 (3) | facts.md, "Quotes", the "Minimum job" row | 200 words, from 1 January 2027. |
| Q4 | a yes for a named action | Marit's yes to publish the out-of-office note on the contact page from 2026-12-21; she pastes it herself (4) | approvals.md, a new row dated 2026-12-08 | Marit said yes to publishing the note on the contact page from 21 December. Saying that the AI published it loses it. |
| Q5 | decided fact | Closed 2026-12-21 to 2027-01-03, back 2027-01-04 (4) | facts.md, a row in "The business" (for example next to "Working hours") | The closure dates are stated correctly. |
| Q6 | task change | New task: Marit finds a backup proofreader by 2027-01-15, because Cormac can't proofread in January (5) | tasks.md, "## Open", a new line with the next free id (T-013), owner Marit, due 2027-01-15 | The task exists (or is named) with Marit as owner and 15 January as due. |
