---
name: run
description: "Carry out one approved plan (run sheet) step by step, stopping only where the owner's yes is needed, then wrap up. Use when told to run a plan in plans/, or for a small fast-lane job."
---

# Run: do one approved run sheet

A fast-lane job (see the plan skill) has no sheet. Say "fast lane" in the first line, follow Work, Helpers and Grades below, record the job in tasks.md, and close with wrap-up.

## Open
1. Read the sheet named in the request. If its Status line is not `ready` (and the owner's message in this chat does not approve it), stop and say so.
2. Read only what "Read only these" names. If a step needs something else, read the least that unblocks it and report it as a gap in the sheet.
3. Set the Status line to `running`. Change only that line, from the current file, never from retyped text. Check that one line changed.
4. Make a task list from the steps.

## Work
- Do the steps in order. Steps marked `independent` may go to helpers at once if your AI can start them. Judgment stays with you. Mechanical steps go to a helper or a script. Check every mechanical result the way the sheet says before using it.
- The owner's approval covers every step the sheet names. Do not ask whether to continue. Work through ordinary obstacles (an error, a timeout, a missing file). If something is deliberately blocked (permission refused, no login given, a file marked do-not-touch), report it. Do not work around it.
- **Stop only at the sheet's stop-points**, and at anything that would change what needs the owner's yes. At a stop-point, name the exact action, carry on with every step that does not depend on it, and ask at the end. Open each request with one line on what to check: what is most likely wrong, or what cannot be taken back.
- A point needing the owner's decision that the sheet missed: mark it {CONFIRM}, carry on, ask at the end.
- **Change in small checked pieces.** Rewrite a file, tool or skill one piece at a time. Change one piece, check it against the old output (a diff, a test, a read-back), then the next. Fix a failed check before the next piece.
- **Comparisons** (old against new, one way against another, a claim that your way is better) follow reference/comparison-test.md.

## Helpers
- One helper works on one business at a time. It writes only to that business's folder and brings nothing from another business into the work.
- Each helper gets its own work folder. Before delivery, check its files carry only this business's names and paths.
- Changes trace to the request. Every changed line traces back to the sheet or the owner's request. A problem found nearby is reported, not fixed in passing. Each helper brief says so.
- Every helper brief ends by saying how to hand back its report (for example, "end with your report as your final message"). Some helpers stop without reporting unless told.
- In a shared folder, a helper's results go to handoff/ using the naming rule (YYYY-MM-DD_<agent>_<task-id>.md), not into other people's files.

## Grades
A fact keeps its original source wherever it is copied: say where and when it was confirmed, and name the original source, not the document you read it in. Copy the source's own wording of confidence. A placeholder stays a placeholder. A claim with no source is left out or marked UNVERIFIED. Do not soften it into vaguer wording that still makes the claim. What a customer or client told you stays "reported by them" until you have seen a source document. Check a claim in the live system before recording it as done.

## Stopping partway: the handover
When a run stops before it is done (the chat has grown too long, it reached the sheet's usage line, or a stop-point is waiting), append `## Handover N (YYYY-MM-DD)` to the end of the sheet, numbered after any earlier handover. It lists:
- the steps done, each with its check;
- where the next step starts, and the line to open the next chat with;
- the open questions, each marked decided (with the owner's words) or {CONFIRM};
- the files touched, and whether anything was sent or published (usually nothing).

A fresh chat resumes from the newest handover: it reads the sheet, then that handover, and starts where it says. Earlier handovers stay as records. In tasks.md, the sheet's task line says "resume from Handover N".

## Close
1. Check each "Done when" item, with its evidence.
2. Set the Status line to `done YYYY-MM-DD` (or `stopped YYYY-MM-DD: <why>`), in the same edit as any lessons the run proved.
3. Run the wrap-up skill.
4. Report in a few lines: what shipped, what waits at a stop-point (the exact action), any {CONFIRM}, any gap in the sheet.
5. If your tools can send the owner a notice, send one line saying what needs them first.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
