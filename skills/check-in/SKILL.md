---
name: check-in
description: "Run a monthly check-in on your own business with an AI: a dated backup, a read-only website check, follow-up flows, a tidy task list, lessons and a one-page recap."
---

# Check-in (monthly)

Done the same way every month, even when nothing changed. One business at a time: read only that business's folder. **Nothing is fixed during the check:** every finding becomes a task in `tasks.md` with an owner and the date seen.

## 1. Backup (dated)
Make a copy of the business's setup and files, and date it (YYYY-MM-DD).
- Files: copy the business folder to a place outside it (a second drive or a cloud folder the owner chooses), named with the date. Keep the last three; ask the owner's yes, naming each older copy, before deleting it, and read its name first. Never delete this month's.
- Setup in online tools (website, forms, automations, calendars): use each tool's own export or copy feature, or take screenshots of settings. Customer records are not part of this backup unless the owner decides so.
- Record in `facts.md` or the recap: what was copied, where, the date, and what was left out.
- Until a trial restore has been done once and recorded, call it a "backup copy", never a "restore".
If your AI can't reach those tools, it lists the steps for the owner and records the date the owner says it was done.

## 2. Website check (read-only, signs in to nothing)
For each live page:
- It loads, and its links and forms are reachable.
- The page source as served has no leftover notes: comments, drafts, {CONFIRM}, names of tools or people.
- A page meant to be hidden from search is hidden by what the server sends: the robots tag in the served HTML or the `X-Robots-Tag` header. The page setting alone is not evidence.
- Phone, email, address and hours on the page match `facts.md`.
- The domain records (web, mail) still answer as `facts.md` records them. If none are recorded, write this month's answers down as the first record and say so.
If your AI can't fetch pages, it asks the owner to paste the page source or open each page and report.

## 3. Follow-up and review-request flows
Confirm that the automations that ask for reviews or follow up with customers are still switched on. Their send history shows customer details, so the owner looks at it, not the AI. A stopped one becomes a task.

## 4. Tidy tasks.md
Move Done items older than the last month to `archive/tasks-YYYY.md` (keep their lines unchanged). Check every Waiting item has who and since when, every line has an owner, and overdue items are listed for the owner.

Then run the health check: `python3 tools/health_check.py` in the business folder (if your AI can't run code, read the files for the same things). It lists facts copied into a second file, tasks with no owner, waiting items older than 14 days, facts not checked in six months, and broken links. Each finding becomes a task, except stale facts: ask the owner about those one at a time ("Is this still true: <fact> = <value>?"). A yes updates that row's Date to today; a change is written in with the owner as source; "not sure" makes the value {CONFIRM}. Writing down the owner's answer records a fact; it is not a fix.

Then check the OPS version: read the version line at the top of AGENTS.md. If you can open web pages, compare it with the latest release (https://github.com/simplymartinops/ops-starter/releases/latest). If it's older, add a task "Update OPS to {version}" with the latest version filled in, owned by the owner, pointing to the "Updating" section of the OPS README (https://github.com/simplymartinops/ops-starter#updating). Change nothing yourself.

## 5. Lessons
Read `lessons.md`. A lesson that has proven itself goes into the file it belongs to; one touching what needs the owner's yes, a price or term, legal text, or anything the public sees becomes "Proposed: ..." owned by the owner (their first name) (see the `tasks` skill). Drop one-off notes.

## 6. Monthly recap (one page)
Fill `reference/recap-template.md` from `facts.md` and `tasks.md`: what changed, requests and outcomes, backup date, what is coming up. Rules:
- Every line comes from the folder or a figure the owner read from the tool's own reports this month. Never write a change that was not made.
- Counts only (leads, bookings, reviews). No customer's name or personal data.
- Never promise results (rankings, leads, uptime): state what was done and what the tools show.
- Check the draft: every change is in `tasks.md` or `handoff/`; the backup date equals the copy's date.
- The owner reads it before it goes to anyone. Anything sent outside the business needs the owner's yes (see `rules.md`).

## 7. Finish
Add the findings as tasks, add a "Next check-in" task due about a month out (owned by the owner, who puts it in their own calendar), and say in a few lines what was found.

## Never
- Never fix, publish or change settings during the check.
- Never read customers' records through the AI unless the owner has decided how that is handled.
- Never state a price from memory; point to the owner's price file.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
