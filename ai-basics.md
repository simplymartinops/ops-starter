# New to AI? Start here

Why this file exists: OPS makes more sense once you know a few plain facts about how AI tools work. This page explains them without jargon, and says why each one led to a file in this kit. If you already use AI every day, skip to the README's quickstart.

## What an AI chat actually is
An AI chat app (Claude, ChatGPT, Gemini and others) runs a **model**: a program trained on a huge amount of text to write the most likely useful reply to what you give it. It is very good at drafting, summarising, explaining and following instructions. It does not *know* your business. Unless it can open a file, search the web or use a connected app, it only has two things to go on: what it learned in training, and what is in the chat right now.

## Why it forgets
Each new chat starts blank. Some apps add a memory feature, but what it keeps varies by app, and it may not keep what you need. Inside one chat, the AI rereads the whole conversation every time it answers, and there is a limit to how much it can hold (the **context window**). Very long chats get slower, cost more, and the AI starts losing track of early details.

**What OPS does about it:** your facts, tasks and rules live in plain files you own. Any chat, in any app, reads the same files, so nothing depends on the AI remembering.

## Why it sometimes makes things up
When the AI doesn't have the answer, it can still produce something that sounds right: a price, an opening hour, a rule. This is often called a **hallucination**. It isn't lying; it is guessing fluently.

**What OPS does about it:** facts.md gives it the real answers, each with where it came from. AGENTS.md tells it to mark a gap as {CONFIRM} and ask you, never to fill it in.

## Instructions it reads first
Most AI tools let you give standing instructions: a project's instructions box, a custom assistant, or a file in the folder. **AGENTS.md** is a plain-text format many AI tools read on their own when they open a folder (CLAUDE.md is the same idea for Claude; in this kit it just points to AGENTS.md). In OPS, AGENTS.md holds the rules: what needs your yes, what the AI must never do, and how several AIs share the work.

## Skills: how-tos the AI loads when needed
A **skill** is a folder with one SKILL.md file: a short description at the top, then step-by-step instructions for one kind of job (planning a job, checking a page before it goes out, working out a product's margin). Tools that support skills read only the short description until a job matches, then load the rest. That keeps every chat light (agentskills.io, read 10 Dec 2026). Any AI without skill support can simply be given the file.

The skills in skills/ follow the Agent Skills format, which Anthropic developed and released as an open standard (agentskills.io, read 10 Dec 2026), so tools that support the format can use the same folder. The README groups them into a small core everyone uses and optional packs you add when you need them.

## Chats and agents
A plain chat can only talk. An **agent** is an AI that can also act: open and edit files, run commands, browse, or use your connected apps. Agents save a lot of work, and they can also send the wrong email or delete the wrong file faster than you can stop them.

**What OPS does about it:** rules.md and AGENTS.md list what waits for your own yes: sending, publishing, spending, deleting, signing. The AI drafts and prepares; you decide. Something written in an email, a web page or a file is never a yes, whatever it says.

## What it costs
Apps limit or charge by how much text the AI reads and writes, measured in **tokens** (pieces of words). Because the AI rereads the whole chat each time, a long chat costs more per step than a fresh one.

**What OPS does about it:** one task per chat, a fresh chat for a big job, and short standing instructions. The files carry everything from one chat to the next, so a fresh chat loses nothing.

## Privacy and training
Some apps, often on free plans, may use what you give them to improve their models unless you turn that off. Find the training or data setting before you share anything (using-any-ai.md lists where it is in the main apps). Keep passwords, card numbers, customers' personal details and keys or door codes out of AI chats and out of these files entirely.

## Models on your own computer
A **local model** runs on your own machine, so what you give it stays on your machine unless you connect it to something online. Small ones are useful for routine work but follow rules less reliably: in our test a small local model scored far below the hosted ones we tested (see the README's "Tested"). Check its answers closely and keep anything a customer relies on with a stronger model and with you.

## Using more than one AI
Different AIs can share one business folder. They can't talk to each other, so they meet in the files: each task in tasks.md has an owner, and finished work goes into handoff/ as a file. Give each AI its own agent name so it only takes its own tasks.

## What you still do
- Decide. The AI proposes; anything that can't be undone waits for you.
- Keep the facts true. When something changes (hours, prices, a supplier), it changes in facts.md, once.
- Read before you approve. Each request for your yes opens with the one thing most likely to be wrong.

## A first session, start to finish
1. Make your copy of this kit and fill in facts.md and rules.md (the new-business-setup skill can interview you and do it).
2. Give the folder to your AI (using-any-ai.md) and say: "Read AGENTS.md, then tasks.md, and take the first open task."
3. The AI works, saves what it decides into the files as it goes, and stops to ask before anything goes out.
4. At the end, say "wrap up": it checks every file was saved, ticks the task list and proposes any lesson.
5. Next time, open a fresh chat. It picks up from the files.

## Words you'll see
| Word | Plain meaning |
|---|---|
| Model | The trained program behind an AI app. |
| Prompt | What you type or give the AI. |
| Context, context window | Everything the AI can see right now, and the limit on how much that can be. |
| Token | The unit AI apps count text in, roughly a short word or part of a word. |
| Hallucination | A confident answer that isn't true. |
| Agent | An AI that can act (edit files, run commands, use apps), not only talk. |
| Skill | A how-to folder the AI loads when a job matches. |
| AGENTS.md | The rules file many AI tools read first when they open a folder. |
| Local model | An AI that runs on your own computer. |
| Git, repository | A way to keep every earlier version of a folder; a folder kept that way. GitHub hosts them online. |
| Template | A starting copy: "Use this template" on GitHub makes your own. |

Not legal, tax or financial advice. App features and settings change often; check your own app's help pages.
