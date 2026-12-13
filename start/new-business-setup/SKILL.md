---
name: new-business-setup
description: "Set up the OPS folder for your own business with a short guided interview: about twenty plain questions, a few at a time, each answer written into its file as it comes. Use when a business has no folder yet, or its facts.md is still blank."
---

# New business setup: the guided interview

One folder per business. Never mix two businesses' facts: each AI works on one business at a time and reads only that business's folder. For a single business the folder root is the business folder; for several, each gets its own folder at the top level of the OPS folder (for example `bright-bakery/`, beside `examples/`). examples/ holds only the made-up examples.
If a folder with facts already exists for this business, stop and tell the owner: do not write over existing work.

## 0. Before the first question
- **Where the files go.** One business: the working files at the folder root (facts.md and tasks.md are already there). Several businesses: copy `templates/new-business/` to a new folder for this one, if the folder has it; otherwise make the folder and copy facts.md and tasks.md into it.
- **What's already given.** Read anything the owner has already said or added (notes, a brief, a website address). Skip every question below it already answers; save each source into the folder as it arrives.
- Tell the owner, in two lines: about twenty short questions, a few at a time; "not sure" is a fine answer; nothing is sent, published or paid during setup.

## 1. The interview
Ask three to five questions at a time, in this order. Plain words, one short line each. Wait for the answers, write them into their files (step 2), then ask the next group.

**A. The business**
1. What's the business called?
2. In one sentence, what do you do?
3. Where are you? (A town or area is enough.)
4. When are you open, or when do you work?

**B. What you sell**
5. What are the main things you sell? (A few is plenty.)
6. Do you want prices in the files? If yes, what are they? (Only prices you give are written down.)
7. How far ahead do customers need to order or book?
8. How do customers pay you?

**C. How customers reach you**
9. How do customers get in touch? (Phone, email, a form, social messages.)
10. Your website or social page addresses, if you have them.
11. Is there anything you never want said to a customer?

**D. Who works there**
12. Who works in the business? (Roles and first names only.)
13. Your main suppliers or tools (for example: flour supplier, booking app).

**E. What needs your yes**
14. Here is the usual list of what an AI asks you before doing (read out the list in `rules.md`, or AGENTS.md section 3 if there is no rules.md yet). Keep it as is, or change anything?
15. Anything else the AI must always ask you about first?
16. Will customers' personal details ever go into an AI chat? (If yes: they shouldn't until you have decided how that is handled; check the rule with an official source or a professional you trust. Setup goes on without them.)

**F. Which AIs, and the first jobs**
17. Which AIs will work on this? Give each a short name (for example claude, chatgpt, gemini, local).
18. What will each one mostly do?
19. What are the first three jobs you want done?
20. Anything you already have that the AI should read (notes, a menu, a price list)?

If the owner skips a question or says "not sure", write {CONFIRM} for it and move on. Don't ask the same question twice.

## 2. Write each answer as it comes (AGENTS.md section 8)
After each group, write what you learned, then say in one line what you wrote:
- **facts.md:** one row per fact, value in the owner's own words, adding nothing. Source: `owner, in setup` (a document the owner gave is named instead); Date: today. A "not sure" or a skipped answer is `{CONFIRM}`. Credentials (licences, insurance, years in business, response times) stay {CONFIRM} until a document is seen. No price unless the owner gave it. The answers to questions 11 and 16 are facts: they go here, not in rules.md. Delete template rows the business doesn't need.
- **rules.md:** made from the answers to questions 14 and 15 only, before the interview ends. If missing, create it with the heading `# What needs my yes`, the owner's confirmed list as plain lines (the list from AGENTS.md section 3, all nine lines, copied word for word, with only the owner's changes), then the line "Everything AGENTS.md section 3 lists needs a yes too, even where this list doesn't name it." Add no rule the owner didn't ask for.
- **tasks.md:** the three first jobs (question 19), and one task per {CONFIRM} that blocks work, each with an owner (a first name, an agent name or `any`), the next free id, `added` today and `due none` unless the owner gave a date. Replace the template's example lines. A task points to a fact instead of copying it: "Update the website with the opening hours in facts.md", not the hours themselves, so a change is made in one place.
- **AGENTS.md:** for one business, add the business's name, and each agent's name and what it mostly does (questions 1, 17 and 18), to facts.md under "People and roles". For a business in its own folder, fill that folder's AGENTS.md from the template instead.
- **approvals.md:** not made in setup. Tell the AI's future self, by a line in tasks.md's notes or the report: the first time the owner gives a yes for a named action, create approvals.md with the header row `| Date | What was approved (exact) | Who said yes, and how | Where the text lives |` and add that yes as its first row.
- lessons.md, checklist.md, plans/ and handoff/ are made when first needed.

## 3. Check before you finish
- Run the health check if the folder has tools/health_check.py and you can run code: `python3 tools/health_check.py` in the business folder. Otherwise read the files for the same things: a fact copied into a second file, a task with no owner, a waiting item with no date, a broken link.
- No fact appears only in `tasks.md`; no rule appears in `facts.md`.
- Every task has an owner; every {CONFIRM} is named.
- Nothing from another business is in the folder.

## 4. Report to the owner
In a few lines: what was written and where, how many {CONFIRM}s remain and the three that block most, the first tasks and who owns them, and anything that needs their yes. If your AI can't write files, give the owner each file's text to paste, after each group, not only at the end.

## Never
- Never invent a name, number, price, date, address, hour, credential or URL. Mark it {CONFIRM}.
- Never send, publish, sign or spend as part of setup.
- Never ask for, or offer to take, a password, login or access code; if the owner offers one, say not to share it here.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
