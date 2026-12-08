# Run sheet: update the weekly route page
Source: Dara's request of 2026-11-29 (route changed; Mallowfield Green moves to Saturdays).

Status: done 2026-11-30

## Outcome
The route page at brindlewick.example/route matches the route in facts.md and tells customers how to book.
Done when: Dara has read the page live and says it is right, and a test booking from the page reaches the booking list.

## Read only these
- facts.md (the weekly route, how we work)
- rules.md
- approvals.md

## Steps
1. claude: reads the weekly route table in facts.md and drafts the new page text, one section per day. Check: every day and neighbourhood in the text matches the table, line by line.
2. chatgpt: reads the draft cold, with only facts.md, and lists anything unclear or missing for a customer. Check: its list is empty or each item is answered.
3. script: a link checker runs over the draft page. Check: it reports zero broken links, and the booking form link is the one in facts.md.
4. Dara: reads the final text and gives a yes to publish, naming the page. Check: her yes is in the chat and recorded in approvals.md.
5. Dara: publishes the page (or says "go" and the AI gives her the steps). Check: the live page opens on a phone and a laptop.
6. claude: submits one test booking from the live form, using Dara's own number. Check: it appears in the booking list within five minutes; the test line is then removed.
7. claude: moves T-011 to Done by the Finishing rule in AGENTS.md section 4 (result: approvals.md, 2026-11-30, and the live page). Check: the line reads back in Done.

## Stop-points
- Before step 5: nothing goes live without Dara's yes on the final text.
- If the test booking does not arrive: stop, do not retry more than once, tell Dara.

## Took the default on
- Page layout: kept the existing layout, text only.
- Saturday hours: the same as the weekday hours in facts.md.

## Rigor
standard: each step's own check, then every "Done when" item read back at the end. A public page, but only text from facts.md, so no outside reader was needed.
