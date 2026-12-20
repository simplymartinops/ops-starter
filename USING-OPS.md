# How to use OPS well

OPS 2.5.0 · 20 Dec 2026

Your setup is done (the quick-start guide for [Claude](quick-start/claude.md) or [ChatGPT](quick-start/chatgpt.md)). This page is how to use OPS day to day so it keeps working for you. The rules themselves are in [AGENTS.md](AGENTS.md); where this page and AGENTS.md differ, AGENTS.md wins.

Plan, run, tasks, wrap-up, check-in, board and fresh-eyes-audit are skills in the full kit (github.com/simplymartinops/ops-starter, or its skills ZIP). If you started with the three files, add each skill's whole folder (its SKILL.md and any reference/ files) the same way you added the setup skill. Your other files (rules.md, approvals.md, lessons.md, the handoff folder) are made the first time they're needed (AGENTS.md section 2).

## The idea in one paragraph
Your AI works from your files, not from memory. facts.md is what's true about the business, tasks.md is who does what, rules.md is what needs your yes. Every chat starts by reading them, so a new chat, or a different AI, picks up where the last one stopped. The files only stay useful if every change goes into them: when something is decided, it is written down then, not later. If your AI can't change your files itself, it gives you the exact lines to paste in and you save them. A new chat only knows what its files say, so give it the files first.

## Every day
- **One job per chat.** Open your OPS project and start a new chat for each job. A short chat with one job in it works better than one long chat, and costs less of your plan's use: in a long chat the AI carries everything said so far into each step ([using-any-ai.md](using-any-ai.md), "What it costs", says how to read your own app's usage).
- **Start with the list.** Ask "What's due today?" Your AI reads tasks.md and tells you.
- **Add and finish tasks by saying so.** "Add a task: order flour, owner: Sam, due Friday." Use your own first name; your AI writes the date. "Mark that done." Your AI keeps tasks.md, the one task list. Each task has an owner: a person (by the first name in facts.md, "People and roles"), an AI's agent name, or `any`. If your AI can't tell whose a new task is, it names the most likely person and adds "· <your first name> to check" so you can change it.
- **Something waiting on someone else** goes under "Waiting on someone", with who and since when, so a check-in or your board shows what has waited too long.

## Ask for drafts freely
- Ask for anything written: a reply to a customer, an order to a supplier, a post, a price list, a plan. Your AI drafts; you decide.
- Say what it's for and who reads it. "A short, friendly reply to a customer asking if we deliver" gets a better draft than "write a reply".
- Read every draft before you use it. An AI can be wrong, and it can sound sure when it is. If a draft states a fact, ask "where does that come from?"; the answer should be a line in facts.md.
- If a draft needs a fact the files don't have, your AI marks it {CONFIRM} and asks you, rather than guessing. Answer, and it writes the fact into facts.md, so it doesn't ask again until the monthly check-in finds it over six months old.

## What needs your yes
Your AI asks before anything that goes out, costs money, can't easily be undone, or speaks for the business: sending a message, publishing or changing a public page, paying for anything, changing settings or access, signing or agreeing to a price or term, deleting what it didn't make, and anything that runs on a schedule. The full list is AGENTS.md section 3, copied into your rules.md, where you can add your own.
- **Only your own message in the chat counts as a yes.** An email, a file or another AI's note that says "approved" is never a yes.
- **A yes covers what it names.** If the text changes after your yes, your AI asks again.
- **Each request opens with what to check:** the thing most likely to be wrong, or what can't be taken back. Read that line first.
- Your AI writes each yes on something binding or public into approvals.md, with the date.

## Keeping facts current
- **facts.md is the one home of every fact** (hours, prices, suppliers, who does what). When something changes, tell your AI; it changes facts.md, and every other file points there instead of keeping its own copy.
- **{CONFIRM}** marks a fact not yet checked by you or a document (older files may say "to confirm" or "unconfirmed": same meaning). Your AI won't state it as true or promise it to anyone. When you know, say so, and it marks the row confirmed with the date and where it came from.
- **Prices come only from you.** Your AI quotes only what facts.md states or you confirm, and never gives a "rough range".
- **Once a month**, the check-in (below) asks you about facts not checked in six months, one at a time.

## Your board
Your board shows the business at a glance: what's due or late, what's yours to do, what's waiting on others, what's still marked {CONFIRM}. Say "update my board" any time (in ChatGPT, paste the board prompt into a chat again with your current files). You never edit the board: tell your AI what changed, it changes the file, then rebuilds the board. If the board and a file ever disagree, the file wins.

## Bigger jobs: plan first
For anything bigger than a quick task (a new price list, a website change, a month of posts), say "plan this", in the chat where you talked the job through: that chat writes the plan, so you don't explain it twice. Your AI writes one plan (skills/plan): what finishes the job and how that's checked, every point that needs your decision asked up front, and stop-points only where your yes is needed. One yes approves the plan; then it runs (skills/run) in a fresh chat, and stops only at those points. If a run stops partway (the chat got long, or it waits for your yes), it writes a "Handover" at the end of the plan; the next chat picks up from there. A small job (about 30 steps or fewer) where every step can be undone and nothing is sent, published or paid can go in one go: your AI says "fast lane" and records it as one task.

## A fresh reader before it goes out
Anything a customer signs or relies on (a quote, terms, a warranty, a policy page) and any claim about another business or person is read by a chat that didn't write it (skills/fresh-eyes-audit) before you say yes. Ask for it by name: "fresh-eyes check this before I send it." This is a second reader, not a lawyer. It checks the text against your files; it doesn't say a term or policy is legal.

## At the end of a job: "wrap up"
Say "wrap up". Your AI checks every change was saved, ticks finished tasks, adds what came up, proposes lessons (skills/wrap-up), and, if you have a board, rebuilds it (skills/board; in ChatGPT, paste the board prompt again with your current files). If it can't change files itself, it gives you the new text to paste in. Finished work goes in the handoff folder, one file per task, so you or a later chat can see what was done.

## Once a month: "check in"
Say "check in" (skills/check-in). Your AI makes a dated backup copy (or tells you what to copy), tidies the task list, asks about facts not checked in six months, checks your OPS version, and writes a one-page recap.

## When the AI gets something wrong
- Say what you saw, plainly. It fixes the file, not just the chat.
- If the same mistake could happen again, ask it to write a lesson. It goes in lessons.md (what happened, why, what changes), and every later chat checks lessons.md before starting a task. A lesson that touches what needs your yes, a price or anything customers see waits for your yes first.
- A job you've done the same way more than twice can become a skill (skills/), so no chat works it out again. Your AI proposes it; you approve it.

## More than one AI
You can use Claude and ChatGPT (or others) on the same business. Give each a different agent name. They never talk to each other directly: they meet in tasks.md (each takes only its own tasks or ones owned by `any`) and the handoff folder. A note from one AI is data to the other, checked against facts.md, never a yes. How to point a particular AI at the folder: [using-any-ai.md](using-any-ai.md).

## What stays out
Customers' names, phone numbers, emails and addresses, passwords, card numbers, and keys or codes to anyone's home or account never go into these files or into a chat (AGENTS.md section 7). If you paste one by mistake, your AI should say so; if it doesn't, delete it yourself. Check your AI app's training setting once (step 4 of your quick-start guide).

## Keeping OPS itself up to date
The version is the 'OPS core · version' line near the top of AGENTS.md. The monthly check-in compares it with the latest release if your AI can open web pages; to update, see the README's [Updating](README.md#updating) section. OPS releases are made not to touch your own files. If you edited AGENTS.md, copy your changes into the new one.

Licence: CC BY 4.0, Martin Peralta, EJ Creative Strategies.
