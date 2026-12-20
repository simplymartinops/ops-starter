---
name: plan
description: "Plan a job before doing it. Settle everything, save one run sheet, get the owner's yes. Use when the owner says \"plan this\" or \"write a run sheet\"."
---

# Plan: one run sheet per job

A big job has a **plan** and then a **run**. The plan settles everything and gets one yes from the owner. The chat where the owner has already talked the job through writes the plan itself and gets the yes there; a separate plan chat is used only when that talk hasn't happened yet. Either way, the plan produces the sheet and does none of the work. The **run** (see the run skill) does the work in a fresh chat, with as little of the owner as possible. The one exception is the fast lane.

## Fast lane: plan and run in one go
Skip the sheet when all of these hold:
- the job is small (under about 30 steps);
- every step can be undone;
- nothing is sent or published, and no money moves.

Say "fast lane" in the first line. Record the job in tasks.md (what was done, how it was checked). The fast lane never skips what rules.md says needs the owner's yes. If a stop-point from AGENTS.md section 3 or rules.md comes up, stop there.
Anything public, signed, paid or deleted gets a plan and a separate run.

## Settle before writing
- **What finishes the job, and the check that proves it** (a read-back, a test, a sent message you can see).
- **The exact files**, folders, tasks and skills the run needs. Look each one up now. A run that has to search was given a bad sheet. If you cannot find something, mark it {CONFIRM} for the owner. Never guess.
- **Every point that needs the owner's decision.** Ask the owner only where no sensible default exists, the step cannot be undone, or it reaches someone outside the business. Ask those now, so the run has none left. For everything else take the sensible default and list it in the approval message as "Took the default on: ...". The owner can overturn any of them in one reply. Whatever cannot be settled becomes a stop-point.
- **Which steps need judgment and which are mechanical.**
- **Cite only what exists.** Open each file or section the sheet names before citing it.
- **A check on fetched text quotes the real first line**, read before the sheet is written, not remembered.
- **A named test set is checked for whose it is.** Say what each item is and who owns it, so a customer's material is not used as test material by default.
- **A fresh reader for anything others rely on** (a claim about a third party, anything signed): use the fresh-eyes-audit skill and let it choose the reader.

## The sheet's shape
Save as plans/YYYY-MM-DD-<short-name>.md in the business folder, copied from templates/run-sheet.md. The name keeps its date. Sections, in this order:
1. **Title and source**: what request it comes from, the date, and what the owner approved (the owner's own words where they decide something).
2. **Status line**, one line: `Status: draft`, then `ready` on the owner's yes, `running`, `done YYYY-MM-DD` or `stopped YYYY-MM-DD: why`.
3. **Outcome**: one or two sentences, then "Done when:" with the checks.
4. **Read only these**: the sheet, then each file (with section), task, skill and folder. Nothing else is read. A run that needs more says so in its report.
5. **Steps**: numbered, each saying who does it (the AI for judgment; a helper or a script for mechanical work) and how each mechanical step is checked (diff, search, read-back). Mark steps that need no earlier step as `independent` so the run can hand them to helpers at once.
6. **Stop-points**: only what needs the owner's live yes under AGENTS.md section 3 and rules.md, each named as the exact action. Everything else runs without asking.
7. **Rigor**: `light`, `standard` (the default) or `full`, so a small job does not carry a big job's checks.
   - Light: each step's own check only.
   - Standard: plus every "Done when" check read back at the end.
   - Full: plus a second checker on the outcome (a fresh reader, or a second run compared).
   No setting removes a check that AGENTS.md or rules.md requires.

## Approval
- Give the owner the sheet and a few lines: the outcome, the stop-points, the "Took the default on: ..." list, anything still {CONFIRM}. Open with one line on what to check: the thing most likely to be wrong, or what cannot be taken back (who it reaches, what it costs, whether it can be undone).
- The owner approves with one message. That yes covers every step the sheet names except its stop-points.
- On the yes, set `Status: ready` and add a task line to tasks.md that names the sheet, in the shared format (owner: any, or the AI that will run it).
- A change after approval: edit the sheet, say what changed, and ask again.

## Rules for every sheet
- Never invent a fact. Anything not yet confirmed is marked {CONFIRM}. A fact keeps its original source (see the run skill, Grades).
- Quote a price only if it is in facts.md or the owner confirmed it.
- Anything about law or regulation: point to the official source or a professional the owner trusts. Do not give a verdict.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
