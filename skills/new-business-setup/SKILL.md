---
name: new-business-setup
description: "Set up the OPS folder for your own business (or each business, if you run several) from the template: ask first, fill in facts and rules, add the first tasks. Use when a business has no folder yet."
---

# New business setup

One folder per business. Never mix two businesses' facts: each AI works on one business at a time and reads only that business's folder. For a single business the folder root is the business folder; for several, each gets its own folder at the top level of the OPS folder (for example `bright-bakery/`, beside `examples/`). examples/ holds only the made-up examples.
If a folder with facts already exists for this business, stop and tell the owner: do not write over existing work.

## 1. Ask the owner first, in one message
- The business name and what it sells.
- What needs the owner's yes. Offer the usual list to confirm or change: sending anything to an outsider, publishing, spending money or opening an account, setting a price or binding term, putting anything out for signature, deleting things the AI did not make this session, changing a scheduled task.
- Which AIs will work on it, and the agent name each will use in `tasks.md` and `handoff/` (for example claude, chatgpt, grok, gemini, local).
- Whether the business sells products (then a numbers file is started later, with every value {CONFIRM}).
- Whether customers' personal data will go into an AI. If yes, tell the owner it should not until they have decided how it is handled; check the rule with the official source or a professional they trust. Intake and work with invented example data can go on.
- What material already exists (notes, a brief, a website address). Save each source into the folder as it arrives.
Do not ask the owner for anything they have already given.

## 2. Create the folder
Copy `templates/new-business/` to the business folder, then:
1. **facts.md:** fill only what the owner gave. Every fact the owner or a source gave is marked as reported by the owner, not yet checked, unless a source document was seen. A brief supplied by the business is the business reporting; credentials (licences, insurance, years in business, response times) stay placeholders until the source is seen. Every gap is {CONFIRM} by name. No price unless the owner gave it.
2. **rules.md:** the owner's answers about what needs their yes, in plain lines. Add no rule the owner did not ask for.
3. **tasks.md:** the first tasks, each with an owner (the owner, a named AI, or "any"), the next free id, and a due date or none. Include: the {CONFIRM} gaps that block most, and the owner's first few jobs. Anything waiting on someone carries who and since when.
4. **AGENTS.md:** the pointer every AI reads first: this business's name, the folder layout, and the agent names from step 1. Keep the formats in `tasks` and the handoff naming rule exactly as the template states them.
5. **approvals.md:** the header row only, no entries. Nothing is approved yet.
6. **checklist.md:** blank. It fills as rules are looked up from official sources.
7. **handoff/** and **lessons.md:** empty.

## 3. Check before you finish
- No fact appears only in `tasks.md`; no rule appears in `facts.md`.
- Every task has an owner; every {CONFIRM} is named.
- Nothing from another business is in the folder.

## 4. Report to the owner
In a few lines: what was created, how many {CONFIRM}s remain and the three that block most, the first tasks and who owns them, and anything that needs their yes. If your AI can't write files, give the owner each file's text to paste.

## Never
- Never invent a name, number, price, date, address, hour, credential or URL. Mark it {CONFIRM}.
- Never send, publish, sign or spend as part of setup.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
