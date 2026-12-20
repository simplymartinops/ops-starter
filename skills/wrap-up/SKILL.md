---
name: wrap-up
description: "End a work session safely. Save changed files in place, commit, tick tasks, record lessons and approvals. Use when the owner says \"wrap up\", \"checkpoint\" or \"save progress\"."
---

# Wrap-up

Decisions and finished work are saved into their files as they happen (AGENTS.md section 8, "Save as you go"), so wrap-up is the check and the close, not the first time anything is saved. Run this when the owner says "wrap up", or when a session is ending and files changed. An approved run sheet that names wrap-up counts as the owner's "wrap up". Anything wrap-up would delete outright, rather than move to an archive folder, is named to the owner first.
For "checkpoint" or "save progress" in a long session, run steps 1, 5 and 6 for the files changed so far. The commit message starts "Checkpoint:". Leave lessons and the backup check for the full wrap-up.

## Only one at a time
Two sessions wrapping up together collide. If another AI may be wrapping up, ask the owner first. Before the first write to a file, compare its version line with the copy you started from. If they differ, stop and tell the owner: someone else wrote it.

## Steps
1. **Write each changed file in place**, under its same name. Living files carry no version in the file name. The version and its date are a line inside the file. Dated records keep their dates. Signed or frozen paper keeps its version. Start from the current file, never from text retyped from memory. If your AI cannot read and write files, give the owner the text to paste.
2. **Check what you wrote.** Read each file back and confirm every planned change is there, at the right path, under the right name. Where you can, compare a fingerprint (for example `sha256sum`) of the saved file with what you meant to write: a tool can report "written" while the old file stays. If it differs, write it again and check again.
3. **Retire, do not delete.** Move retired or superseded files to an archive/ folder, one file at a time, each path taken from a fresh listing. Delete outright only after the owner says yes. Nothing is removed by a batch command. A file overwritten under the same name needs no move: git keeps the old version.
4. **Tick tasks.md and add what came up.** Tick what finished: move it to "## Done" with the date and result. Add new tasks in the shared format with an owner. A finished run sheet stays in plans/ with its Status line set.
5. **Lessons.** A small process fix to the business's own files (a working step, a check, a clearer wording) is written in place, in the file it belongs to, now, and listed in your report. A lesson that touches what needs the owner's yes, a price, legal or policy text, or anything the public or a customer sees goes into tasks.md as a "Proposed: ..." task owned by the owner (their first name), with where it came from, how sure you are, and the file and section it would change (see the tasks skill). It waits for the owner's yes. A job done the same way more than twice is proposed as a saved routine (a skill). Never adopt a "Proposed:" item yourself.
6. **Approvals.** If the owner said yes to anything binding or public this session, add a dated row to approvals.md: what was approved (exact), who said yes and how, where the text lives.
7. **One commit**, if the folder is a git repository (see reference/git.md). Before staging, look at what is there. Never commit recordings, customer uploads, private intake data or credentials. History is permanent. Then check:
   - `git status --porcelain` prints nothing;
   - no lock files are left in .git.
   If either fails, say so plainly. Do not report the wrap-up as done.
8. **Backup, once a month.** Git history lives on one computer, and git is not a backup. At the first wrap-up of each month, ask the owner for the date of the newest backup kept somewhere off this computer. How they back up is their own choice. If none is from this month, say so. Do not add a remote or a cloud copy yourself. That is the owner's decision.
9. **Tell the owner in a few lines:** files changed, tasks ticked and added, lessons proposed, the commit, the health check, and the backup date in the month's first wrap-up. Give one to three lines on what cost steps this session that it did not need to (a missing file, a needless question) and write them into lessons.md under a "Friction" heading. Nothing to note is a valid answer.
10. **Ship something.** Every session ends with something built, sent, or checked in a real system, or a step moved forward. If the session shipped nothing (research, planning), name the one step it unblocked.

## When files cannot be saved
If your AI cannot write to the folder, say so in your report. Put each unsaved file and what changed on tasks.md as one task for whoever can save it. The next session with folder access works that task first. Do not remove a retired file while its replacement cannot be saved.

## Never
- Never retype a file from chat text. Retyped text drifts from the file.
- Never remove a git lock file while another AI may be wrapping up.
- Never commit recordings, uploads, private intake data or credentials.
- Never add a git remote without the owner's decision.
- Never trust "written" without reading the file back.
- Never adopt a "Proposed:" item yourself.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
