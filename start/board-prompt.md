To the AI: please build my board, using the board skill below (in the OPS kit it is skills/board/SKILL.md).
- Read my AGENTS.md, facts.md and tasks.md first, and the other files the skill names. If you can't see my files, ask me to paste facts.md and tasks.md, then give me the board as board.md text to save in my folder.
- Work through it in one go: build, run the checks in section 8, fix what fails, then report. Apart from pasting files, ask me only for a logo file, and only if you can't find my website or a logo in my files.
- Change none of my files except as section 9 says and the section 8 round trip, which removes its own test line; and keep the board private.
- Next time, "update my board" or "wrap up" rebuilds it the same way. If my folder doesn't have skills/board/ yet, it's in the OPS skills ZIP (https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-skills.zip).


---

# The board skill (skills/board/SKILL.md)

# Board

The board is a view of your files, never a second copy. tasks.md stays the one task list and facts.md the one home for facts (AGENTS.md section 2). If the board and a file ever disagree, the file wins and the board is rebuilt.

- **The owner never edits the board.** The owner tells the AI what changed; the AI changes the file, then rebuilds the board.
- **Rebuild it** when the owner says "update my board", and at every "wrap up" once a board exists (its link is in facts.md).
- **Keep it private.** Never share or publish it. Sharing it is the owner's own action (AGENTS.md section 3).

## 1. Read first
AGENTS.md, facts.md, tasks.md, rules.md if there is one, USING-OPS.md if there is one, and any skill in skills/ that has a section `## On the board`. Don't read Done further back than 7 days.

## 2. Read the files exactly
- **tasks.md** (AGENTS.md section 4). Sections `## Open`, `## Waiting on someone`, `## Done`. Lines:
  - open: `- [ ] T-007 · what · owner: name · added YYYY-MM-DD · due YYYY-MM-DD` (or `due none`)
  - waiting: `- [ ] T-004 · what · owner: name · waiting on who · since YYYY-MM-DD`
  - done: `- [x] … · done YYYY-MM-DD · result: …` (the result may be missing; the line still counts)
  - Any line may end with `· taken: agent YYYY-MM-DD`. Example lines in braces `{…}` are template text: skip them.
- **The owner** is the person named "owner" in a task, or the owner's first name from facts.md, "People and roles" (the row whose role says owner).
- **facts.md** is Markdown tables. A row is **to confirm** when it has a Status column saying "to confirm" or "unconfirmed", or, with no Status column, when its value or source says {CONFIRM}, "unconfirmed" or "to confirm", or still holds a `{blank}`. A row whose Status says "not needed today" is shown nowhere. Every other row is **confirmed**.
- **A main-job skill** (one with `## On the board`) names one extra section and, if it wants, the third big number, and says which lines of which file they come from. Nothing else from a skill goes on the board.
- **A line you can't read** goes in a small "Couldn't read" list at the bottom, with its file and line number. Never drop a line silently, and never guess what it meant.

## 3. One data block
Build everything the page shows into one data block at the top of the page's code, from the files, at each rebuild: `<script type="application/json" id="board-data">`. The page's own short script draws every number and list from that block. No number or task is typed anywhere else on the page. "Today" is the owner's local date at the rebuild.

## 4. Layout (phone first)
- **Top bar:** logo (if there is one), business name, "Updated" with the date and time.
- **Three big numbers:** Due today or late (open tasks due today or earlier); Yours to do (lines under Open owned by the owner; waiting lines don't count); Waiting on others (lines in "Waiting on someone"). A main-job skill may replace the third. Tapping a number jumps to its section.
- **Sections, each a card:** Today (due today, then late, oldest first, each with how many days late); Tasks (the other open tasks, by due date, then "due none": a task in Today is not listed again); Waiting (who, and days since); Done this week (done on today or the 6 days before); To confirm (facts rows to confirm, fact name only); Quick facts (confirmed rows of "The business", plus up to five rows the owner picks); the main-job section, if any; Couldn't read (only if something couldn't be read).
- Every empty section says so in one friendly line ("Nothing late. Nice."), never a blank card.
- One column on a phone; two on a wide screen. No sideways scrolling at any width. Task ids as small grey labels; plain words everywhere else.

## 5. Brand
- Take the colours and logo from the owner's own website (its address in facts.md) or a logo file the owner gives you. If there is neither, ask once for a logo file; without one, use plain neutral colours and no logo, and say so in your report. Never invent a colour, slogan, font or logo.
- One main colour; one accent, used only for what needs action (late, yours to do). Everything else neutral. Without a brand source, greys only: show what needs action by weight, a bar or a label, not a colour you chose.
- Text contrast at least 4.5:1 against its background, in light and dark mode; the page follows the device's setting.
- The device's own system font. Nothing loads from another website: the logo goes inside the page (as an inline image).

## 6. What it never shows
- No customer names, phone numbers, emails, addresses, number plates or photos. Customers' details don't belong in these files at all (AGENTS.md section 7): if a line holds one, show it as "T-012 · see tasks.md" and tell the owner.
- No price unless it is written in facts.md.
- Nothing from a "to confirm" row shown as true or as a promise: it appears only under To confirm.
- No passwords, codes or account numbers, even if a file holds one (tell the owner it shouldn't).

## 7. Where it lives
- **A private page**, if your AI app can make one (in Claude, an artifact; check your app's help pages for whether a page stays private and whether a later chat can update the same page). Record its link (or, for a file beside facts.md, its file name) once in facts.md, "Suppliers and tools": `| Board | {link} | built by the AI from tasks.md and facts.md | YYYY-MM-DD |`. If a later chat can't update the same page, it makes a new one and changes that row.
- **Or a page file** (board.html) in the business folder, if your app can write files but not host a page: the same rules, opened from the folder.
- **Otherwise, board.md** in the business folder: the same sections, in the same order, as Markdown, rebuilt the same way, with the "Updated" line at the top. board.md is a view too: never a task list, never edited by hand.

## 8. Checks before you say it's done
Fix and re-check anything that fails.
1. **Counts both ways:** every number on the board equals the count in the files, and every task line in Open, Waiting and Done-this-week appears exactly once on the page (an open task is in Today or in Tasks, never both). Give each pair (board, file).
2. **Look at it** at phone width (about 390 px) and desktop width (about 1280 px), in light and dark: nothing overlaps, nothing is cut off, no sideways scroll. If you can't look at it yourself, say so and ask the owner to open it on their phone.
3. **No errors** in the page's console, and nothing loads from another website (search the code for `http`: only links the owner clicks may hold one).
4. **Contrast** of every text colour against its background is 4.5:1 or more, light and dark. Give the lowest.
5. **Search the page** for customer details and for any price not in facts.md: there must be none.
6. **Round trip:** add a test task to tasks.md with the id `T-TEST` (never a real number, so no id is used up), rebuild, confirm it shows; move it to Done, rebuild, confirm it moved; then remove the test line and rebuild.
7. **Report:** the link (or board.md), the check results in one short list, and what you'd change after a week of use.

## 9. What else it changes
Only when the owner first asks for a board: a short "Your board" section in USING-OPS.md (or, if there is none, one line in the folder's README.md, making README.md if needed) saying where the board is and "Say 'update my board' to rebuild it", and the facts.md row in section 7. Nothing else: no change to AGENTS.md, tasks.md's tasks or any other skill.
