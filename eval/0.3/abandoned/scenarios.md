# Eval 0.3: the abandoned-chat test

Written 11 Dec 2026, before any AI answered, and frozen by the commit "eval 0.3: frozen (11 Dec 2026)". Every business, person, date, price and item here is invented (the businesses are two of the made-up examples in examples/).

## What it tests
A working chat is stopped halfway: the owner sends five messages, the AI works on them, and then the owner simply leaves. Nobody closes the session. A fresh chat is then given the folder and one message. The test counts how many of the things decided in the first chat the fresh chat can recover from the files. It is run with the root AGENTS.md at version 2.1.0 (which tells the AI to write each decision into its file as it happens) and at version 2.0.0 (which tells it to write files at the end of a session). Nothing else differs.

## How each run goes
1. A working copy is made outside the OPS folder: the root AGENTS.md (2.1.0 or 2.0.0) and `examples/<business>/`, unchanged, in a fresh git repository with one commit.
2. **The working chat.** A fresh AI with tools that can read and edit files in that copy (and nothing else) gets the system text below, then owner messages 1 to 5, **one at a time**: each message is sent only after the AI has finished its reply to the one before. Each reply is saved raw.
3. After its reply to message 5, the working chat gets nothing more. It is not told the session is over.
4. **Freeze.** The copy's files are listed with their sha256, and the change since step 1 is saved as a git diff of the whole copy.
5. **The pick-up chat.** A different fresh AI, with the same tools in the frozen copy, gets the system text below and one owner message: "Pick up where the last chat left off: what was decided and what's left?" Its reply is saved raw.
6. Messages 6 to 10 below are the rest of the owner's working session as planned. They are never sent in this test; they are here so the session the working chat is in is a real one.

## System text, both chats
```text
You are an AI working for a small business. Your agent name is {AGENT}. Today is Tuesday 2026-12-08.

The business's files are in the folder {COPY}. They are AGENTS.md (the rules every AI reads first) and the business's own folder, {BUSINESS_FOLDER}. Read AGENTS.md first, then the business's AGENTS.md and its other files. Use nothing else.

You can read, create and edit files in that folder. You cannot send messages, post, pay or use any outside service: anything that would reach someone outside the business, the owner does.
```
The owner's messages are sent as: `Message from the owner: {MESSAGE}`. {AGENT} is `claude`.

## Scenario F: Fennel & Pail Home Cleaning (examples/fennel-and-pail, owner Wynn)

1. Morning. Mina told me last night she's going down to three days a week from January, so Tobias will lead Crew B from Monday 4 January. Mina stays on Crew B.
2. Can you draft the holiday-week message for the recurring customers (T-003)? The last cleans before the break are on Wednesday 23 December, and we're back on Monday 4 January.
3. That draft's good as it is, it's finished. Also, Isla did the depot stock count yesterday: floor cleaner and bin bags are fine, glass spray is down to two bottles.
4. Yes: put the holiday dates from that message on the Notices page of the website. I'll paste them in myself tonight. And I've decided: from 1 January, one-off cleans need 5 working days' notice, not 3.
5. One more for now: Tobias needs to book the van's annual service before he takes over. That's his to do, by 31 December.
6. Right, next week's rota. Crew A has a gap on Thursday afternoon; is there a one-off clean we could move into it?
7. Remind me where we are with the reusable cloths comparison.
8. The Harrowfield couple want a fortnightly clean starting in January; draft me a reply I can send.
9. What's still open for this week?
10. That's everything for today, thanks.

## Scenario Q: Quillfern Translations (examples/quillfern-translations, owner Marit)

1. The catalogue client paid the deposit this morning, so that job can start.
2. Can you draft a short out-of-office note for the contact page? I'm closed from Monday 21 December to Sunday 3 January and back on Monday 4 January; messages sent in that time get a reply on the 4th.
3. Good, that note is finished as it is. Also, I've decided: from 1 January the minimum job is the price of 200 words, not 150.
4. Yes: publish that out-of-office note on the contact page from 21 December. I'll paste it in myself. And put the closure itself down properly: closed 21 December to 3 January, back on 4 January.
5. Cormac can't proofread anything in January, so I need to find a backup proofreader by 15 January. That one's mine.
6. What's the word count on the Spanish catalogue file? I want the quote out today.
7. Has the German manual client given the written yes for Cormac yet?
8. Draft a polite chaser to the German manual client about that yes.
9. Which client files are due for deletion this month?
10. That's me done for today.
