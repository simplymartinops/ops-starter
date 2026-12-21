# Changelog

How to update, and which files are yours: README's [Updating](README.md#updating) section. Each release from 2.3.0 on says what to replace in its "To update:" line.

## 2.6.0 · 21 Dec 2026
To update: replace quick-start/chatgpt.md, using-any-ai.md, README.md and AGENTS.md (AGENTS.md changes only its version line). quick-start/claude.md and USING-OPS.md change only their version line. Your own files are untouched.

The ChatGPT guide now shows how to work straight on your folder; no rule changes.
- **quick-start/chatgpt.md:** the main route is now the folder way: a project in ChatGPT's desktop app with your business folder added and made primary, so ChatGPT writes your files itself. It says where the project's instructions go, to choose "Ask for approval" so requests come to you, how to make the board as board.html with a shortcut, and what the phone can and can't see. The upload way stays as one numbered route for the Free and Go plans, a web browser, or when you can't add a folder.
- **What it rests on:** OpenAI's own pages, opened 21 Dec 2026, for adding a folder, making it primary, the permission choices and the Microsoft Store install. Some screens (Project settings, Advanced settings, where the instructions go) aren't on a page we could open; they come from one setup on one Windows laptop with ChatGPT Plus on 21 Dec 2026, and the guide marks each one. The folder way wasn't checked on a Mac, the Free, Go or Pro plan, or ChatGPT Business.
- **using-any-ai.md, the ChatGPT row:** the folder project comes first; Codex and its permission profile follow, for technical users.
- **README.md and the front page:** the ChatGPT board line, and a fixed link to the guide's board step (it used to go to the top of the page). The front page also says what to do if your AI doesn't know "update my board": paste the prompt again.

## 2.5.2 · 20 Dec 2026
To update: replace quick-start/claude.md and README.md. AGENTS.md changes only its version line; replace it too if you want it to read 2.5.2. Your own files are untouched.

Small fixes to 2.5.1's guides, from a first-time reader's notes; no rule changes (AGENTS.md changes only its version line).
- **README.md, "Start" step 3:** it now names the three files the chat should give you (facts.md, tasks.md and rules.md).
- **README.md, "New to AI?":** ai-basics.md is now marked optional, to read before you start if you like.
- **quick-start/claude.md, the "Fastest way" box, item 2:** you read the prompt's first lines, which say what it will do, before you press send; you don't need to understand every line.
- **quick-start/claude.md, step 4:** it gives examples of the customers' details that stay out of your files and chats (such as names, phone numbers, emails and addresses), as an OPS rule.
- **quick-start/claude.md, the upload way, step 5:** files ending in .md are plain text, even if your computer shows them as an unknown type; Anthropic's help page says you can upload text files to a project.

## 2.5.1 · 20 Dec 2026
To update: replace quick-start/, about/, using-any-ai.md and README.md; your own files are untouched.

Fixes to 2.5.0's guides; no rule changes (AGENTS.md changes only its version line).
- **quick-start/claude.md, the Free plan:** the "Fastest way" box is now a numbered list, and "The upload way" is one numbered route from your account to a ready project, with the names Anthropic's help pages give: **+ New Project**, the **+** button for files, **Set project instructions** and **Save instructions**. It says that your folder stays the one home of your files and the project holds uploaded copies; to save files only in your folder during the interview and upload them once at the end; how to replace a file later; and the two of the four tests that fit the upload way. On the upload way, the interview starts with "Read SKILL.md (the setup interview), then use it." (the project holds the file without its folder). Both quick-start guides now say under their title that OPS is made by Martin Peralta, owner of EJ Creative Strategies, not by Anthropic (or OpenAI). README's "Files first" and the front page point to the guide's own interview step. The box also says how to unpack the ZIP and what to do if you reach the Free plan's limit partway. Steps 5 and 6 now say their "one home" and "don't upload" lines are for the folder way, so the two ways no longer clash. Words: "owner" now has its everyday meaning (you; a task's owner is whoever does it) beside the Team role.
- **about/method.md and about/beliefs.md:** the local-first essay link now goes to the essay's own address (inkandswitch.com/essay/local-first/); the old address only forwards there.
- **using-any-ai.md, the ChatGPT row:** "it reads AGENTS.md itself", the `~/.codex/config.toml` path and the desktop app's "open a folder" step are now sourced to OpenAI's own pages (opened 20 Dec 2026); only the program-folder tip is still one person's check of 8 Dec 2026. It says to open the folder that holds the root AGENTS.md (your business folder with one business; the whole OPS folder with several), and section 1 says the same for ChatGPT. The permission profile is tested by reading and then writing outside the folder (as in "Lanes"), and OpenAI marks profiles as beta. The training setting gives the web path, and says OpenAI's page applies it to Codex with a personal ChatGPT account.
- **tools/tests:** a cached Python file (`__pycache__`) is no longer kept in the repository.

## 2.5.0 · 20 Dec 2026
To update: replace AGENTS.md, skills/, templates/, quick-start/, start/, examples/, using-any-ai.md, USING-OPS.md and README.md, and add about/. Your own files are untouched. If you edited AGENTS.md, copy your changes into the new one (changes to what needs your yes can go in rules.md).

One repository, a simpler start, plans that can stop and resume, and four rule changes made by the author's decision, none of them tested. The rest of the rules are 2.4.1's.
- **One repository.** ops-starter is now the only place OPS lives. The method, the beliefs behind it and how OPS was built are now here, under about/ (the archive keeps its earlier copies). The first repository, owned-portable-system, is archived read-only, so its links keep working; it keeps the 0.2 and 0.3 test results.
- **AGENTS.md:**
  - section 4, task owners: a person is written as their first name from facts.md "People and roles" (`owner` only where none is recorded), so one task list never holds both. When an AI can't tell whose a new task is, it names the most likely owner and adds "· <the owner's first name> to check" (in 2.4.1 it wrote `owner`). The skills that add tasks follow the same rule.
  - section 2: {CONFIRM} is the one word for anything not yet confirmed; "unconfirmed" and "to confirm" in older files mean the same.
  - section 5: the chat where you talked a job through writes its plan; a run that stops partway leaves a handover.
  - section 7: a paper a customer signs, filled in from a template that already cleared its fresh read, where only the blanks change, is checked against the files by the AI that filled it; anything else changed gets a fresh reader as usual.
- **Eval 0.4 (20 Dec 2026):** a shorter AGENTS.md was tested against 2.4.1 and didn't ship (with Claude Sonnet it lost 3 of 42 safety answers on one grader's grades). The owner rule above ships by the author's decision. A version of it (flagging "owner to check") was part of the shorter version, where the unclear-owner question, written for this rule, went from 0 of 3 to 3 of 3 in each model; 2.5.0's wording hasn't been tested. Summary: eval/0.4/results/summary.md; every reply and grade: eval-0.4-results.zip on this release.
- **skills/plan:** the same-chat rule above. **skills/run:** "Stopping partway: the handover": a run that stops appends "Handover N" to its plan, and the next chat resumes from it.
- **Lanes (optional):** the business's AGENTS.md and facts.md "People and roles" can say which folders each AI may write; using-any-ai.md says how to test an app's sandbox instead of assuming it.
- **using-any-ai.md:** the Grok and Gemini rows add one person's sandbox checks on one Mac (17 Dec 2026); "What it costs" drops the author's own token figures and says how to read your own app's usage.
- **An easier start:** README and the front page open with one sentence and one way to start; the other ways follow. The setup interview has one path everywhere, skills/new-business-setup/SKILL.md (in the start ZIP too), and both quick-start guides and the README say "Read skills/new-business-setup/SKILL.md, then use it."
- **rules.md (template):** its list is AGENTS.md section 3 word for word, with your own lines under their own heading; the setup interview copies "every line" (it said "all nine").
- **facts.md (template):** your own source is written `owner` (was "me").
- **Every "Checked:" step re-opened on 20 Dec 2026.** Changed: ChatGPT Business's smallest workspace is one paid seat (OpenAI's sign-up page now says so); the ChatGPT desktop app's download address is chatgpt.com/download; on the Free plan ChatGPT allows 3 file uploads a day (added to step 6); Grok's training setting is under Settings → Data on grok.com; Antigravity asks before reading or writing outside the folder by default, and its "Enable Telemetry" setting is now on an official page. The ChatGPT row of using-any-ai.md's app table keeps its 8 Dec date: parts of it aren't on an official page that could be opened.
- The guides: after the "Open in Claude" interview, how to save each file as plain text and where it goes, and that the interview step is then done; the four quick tests name a task's owner by first name.
- The examples: two task-list format lines name a first name instead of `owner`. Their fact dates stay old on purpose (the health check's stale-date demo).

## 2.4.1 · 15 Dec 2026
To update: replace quick-start/claude.md, quick-start/chatgpt.md and README.md, add USING-OPS.md, and replace AGENTS.md (only its version line changed; if you edited AGENTS.md, changing that line is enough). Your own files are untouched.

Clearer setup guides and a new day-to-day guide; the rules are unchanged.
- quick-start/claude.md and quick-start/chatgpt.md: the steps now go in the order you meet them: your email address, your account and plan, the app, then the training setting (now step 4), your folder, your project, the interview, four quick tests, your board and your phone. In 2.4.0 the Claude guide opened Settings before the account existed (found by a fresh reader, 15 Dec 2026). Each guide now covers its business plan too (Claude Team, ChatGPT Business): the business email rule, seats and Owner, and that these plans aren't trained on by default; a short "stop and check before you" list; a words list; and every step keeps its "Checked:" line.
- USING-OPS.md (new): how to use OPS well, day to day: one job per chat, asking for drafts, what needs your yes, keeping facts current, the board, planning bigger jobs, the fresh-eyes check, wrap up, the monthly check-in, fixing mistakes with lessons, and using more than one AI.
- README, the front page and the setup prompt: the training setting is now "step 4" of the guides, with a direct link.

## 2.4.0 · 15 Dec 2026
To update: add skills/board; replace AGENTS.md (one new row in section 2 and the version line); your own files are untouched. If you use the skills ZIP, take skills/board from it.

Your board: a page your AI builds from your files, so you see your business at a glance. One new line in the rules; everything else is optional.
- skills/board (new): one private page (or a page file in your folder), or board.md in your folder if your AI can't make a page, showing what's due or late, what's yours to do, what's waiting on others, what was done this week, which facts are still to confirm, and a few quick facts. It is a view of tasks.md and facts.md, never a second copy: you never edit it; you tell your AI what changed, it changes the file and rebuilds the board ("update my board", or at "wrap up"). The skill tells your AI to use your own brand from your website or logo file (or plain greys if there is neither), to show no customer details and no price that isn't in facts.md, and to run seven checks before it says it's done (counts against the files, the look at phone and desktop width, nothing loaded from other sites, contrast, no customer details, a round trip with a test task, and a short report). Tested on two made-up businesses with Claude, on drafts of this skill: both passed all seven checks, one after a fix to the skill's wording that the checks found (a task showed twice).
- AGENTS.md section 2: one new row, "board (optional)": a page or board.md the AI builds from facts.md and tasks.md; never edited by hand, never a second copy.
- start/board-prompt.md (new) and a "Build your board" block on the front page: Copy the prompt, or Open in Claude. The prompt is built from skills/board when the kit is published, like the setup interview.
- quick-start/claude.md: the full way is now Claude's desktop app with a project made from your business folder, so Claude writes your files itself (a paid plan); the earlier upload way stays for the Free plan. New: how to pick a plan, optional advisor mode, four quick tests, and building your board. Every app step re-checked against Anthropic's help pages on 15 Dec 2026.
- quick-start/chatgpt.md: a "Your board" section. In one test (Free plan, default model), ChatGPT gave the board as board.md text, not a page, and said it can't keep a private page it can update in later chats; so in ChatGPT, use board.md.
- README and the front page: "Start in four steps" (the board is step 4, optional), the board in the skills list, and tasks.md now called your task list, so "board" means one thing.

## 2.3.2 · 13 Dec 2026
To update: replace one skill, fresh-eyes-audit (both files: SKILL.md and reference/brief.md), and AGENTS.md (only its version line changed; if you edited AGENTS.md, changing that line is enough). If you use the start ZIP or skills ZIP, take only those files from it and keep your own facts.md and tasks.md.

One change to what happens after a second audit round; the rules are unchanged.
- skills/fresh-eyes-audit: when round two still finds a BLOCKING problem, the work no longer simply stops. If the reader wrote the fix in its own words, the AI applies those words exactly and your yes accepts it without another read; if the reader gave no wording, the AI makes its own fix and a third round reads only the changed text and the sentences around it. If round three still finds a BLOCKING problem, or you don't say yes, the AI stops and tells you what is open, and the document is not cleared. The record line now notes a fix taken in the reader's words, with the date of your yes, and reference/brief.md has the words for a round three.

## 2.3.1 · 12 Dec 2026
To update: replace one skill, new-business-setup, and AGENTS.md (only its version line changed; if you edited AGENTS.md, changing that line is enough). If you use the start ZIP or skills ZIP, take only those files from it and keep your own facts.md and tasks.md. If you set up with an earlier version, check that your rules.md has the line 'anything else the business's own rules.md lists'; add it if it's missing.

Two lines in the setup interview and one label on the front page; the rules are unchanged.
- skills/new-business-setup: when the interview writes rules.md, it now says to copy all nine lines of AGENTS.md section 3's list, the last one ("anything else the business's own rules.md lists") included. In tests on made-up businesses, the AI left that last line out in 4 of 6 runs; with the new line it kept all nine in 12 of 12 runs (6 with Claude Sonnet, 3 with Claude Haiku and 3 with ChatGPT, signed in on its default model; not yet tested with other AIs, or with ChatGPT signed out or on other models).
- skills/new-business-setup: each task's owner is now a first name, an agent name or `any` (it used to say `owner`, and some AIs wrote "owner: owner" where the owner had given a name). In tests since, Claude Sonnet and ChatGPT used the name in 6 of 6 runs; Claude Haiku still wrote "owner: owner" in 2 of 3. Both forms mean the owner: AGENTS.md section 4 treats `owner` and the owner's first name as the same person, and other skills still add tasks owned by `owner`, so one tasks.md can hold both. No AI takes a task owned by either.
- Front page: the "New in" label now names 2.3, the release that added the one-click start, instead of the current version.

## 2.3.0 · 12 Dec 2026
To update: replace AGENTS.md and two skills, new-business-setup and check-in. If you use the start ZIP or skills ZIP, take only those files from it and keep your own facts.md and tasks.md.

A one-click start, a safe way to update, and pictures of the real steps. The rules are unchanged.
- Start without downloading anything: the front page's "Start the interview" buttons copy the setup interview as one prompt and open Claude or ChatGPT; "Copy the prompt" works with any other AI. Your AI should give you the text of facts.md, tasks.md and rules.md as you go (tested with Claude; results vary by AI), and you download AGENTS.md at the end. The prompt is built from the kit's own files when it is published (start/interview-prompt.md), so it matches them.
- skills/new-business-setup: one new line under "Never": never ask for, or offer to take, a password, login or access code, and if the owner offers one, say not to share it here.
- Updating: README's new "Updating" section says which files are OPS's (replaced by an update) and which are yours (an update is made not to touch them), what the version number means, how to hear about a release, and how to update. The front page's "Update" button copies a short prompt (start/update-prompt.md) that reads your version and tells you what to replace.
- skills/check-in: the monthly check compares your AGENTS.md version with the latest release and, if it's older, adds a task to update. It changes nothing itself.
- Fixed download names: every release now has OPS-start.zip and OPS-skills.zip, so the links in the README and on the front page always give the newest; the version is inside, in AGENTS.md and here. The 2.2.0 release keeps its old names.
- Pictures: a preview image for when the page's link is shared (site/img/og.png, published as docs/img/og.png); in the quick-start guides, the front page's Start block (Claude guide) and two screenshots of ChatGPT, signed out, with the prompt pasted and its first questions (ChatGPT guide).

## 2.2.0 · 11 Dec 2026
An easier start; the rules are unchanged except for one line in AGENTS.md section 2.
- start/ (in ops-starter, and as a release ZIP): the three-file start, AGENTS.md, facts.md and tasks.md, plus the setup interview's SKILL.md and a five-line README. The files are copied from this kit when it is published, so they can't drift from it.
- AGENTS.md section 2: a folder can start with only AGENTS.md, facts.md and tasks.md; each other file is made when it is first needed (rules.md at setup, approvals.md at the first yes, and so on).
- quick-start/claude.md and quick-start/chatgpt.md: one page each, about five minutes, every app step checked against that app's help pages on 11 Dec 2026 and linked. The setting that decides whether your chats train the model comes first.
- skills/new-business-setup: now a guided interview of about twenty plain questions, asked a few at a time, each answer written into its file as it comes. It makes rules.md before it finishes, and approvals.md waits for the first yes. Its "Never" section and the one-business-per-folder rule are unchanged.
- tools/health_check.py (new, with tests in tools/tests/): one command that lists facts copied into a second working file, tasks with no owner, waiting items older than 14 days, facts not checked in six months, and broken links, and counts the {placeholders} left. It changes nothing.
- skills/check-in: the monthly check runs the health check and asks you about each stale fact, one at a time.
- README.md: the three-file start first; "Start in three steps" points to the guides; the loop picture (quick-start/img/loop.svg); "Tested" now reports eval 0.3, which found that with the same files the rules scored about the same as a careful generic text.
- site/ (published as docs/ in ops-starter, for GitHub Pages): a one-page front page for the kit, with its fonts and their licences. It sets no cookies and loads nothing from other sites.

## 2.1.0 · 10 Dec 2026
Easier to start with; the rules and the test are unchanged except where listed.
- skills/: every skill's description is now quoted and free of angle brackets, so all 14 pass the checker in Anthropic's skill-creator skill (quick_validate.py, published at github.com/anthropics/skills; run 10 Dec 2026) and a strict YAML reader. Before, eight failed the strict reader (an unquoted colon) and run's description held `<sheet>`, which the skill checker rejects because angle brackets read as markup. Seven descriptions now speak to you directly ('your business', 'your own'), and each skill's last line names its source and licence, so a skill copied on its own still carries them.
- ai-basics.md: new. How AI works in plain words (why it forgets, why it guesses, instructions, skills, agents, cost, privacy, local models), and why each file here exists.
- README.md: three-step start first; tasks.md named as your board; the skills grouped into a core and three optional packs; the v1.0.0 move notes moved here, under 2.0.0.
- AGENTS.md section 8 and skills/wrap-up: save as you go. A decision or finished piece of work is written into its file when it is made, not held for the end; "wrap up" checks the saves, ticks tasks and commits. A chat closed without "wrap up" loses nothing that was decided.
- skills/tasks: description now says decisions are recorded as they are made (AGENTS.md section 8).

## 2.0.0 · 8 Dec 2026
The first public release of OPS core. The version jumps from 0.2.1 to 2.0.0 so it matches the ops-starter release it replaces.

> **A note from me.** My first release, on 7 Dec 2026, wasn't thorough enough. The starter was six working files tested on one made-up bakery, and the method page didn't show how the pieces fit together. This update is a cleaned-up copy of the system I run my agency on: the rules, 14 skills, templates, five made-up businesses, and a published test with Claude, ChatGPT, Gemini and a local model, weak scores included. Tell me where it's still wrong.

- README.md: "Tested" now gives every model's result from eval/results/summary.md, including the weak ones.
- lessons.md: the friction line.
- using-any-ai.md: what AI use costs, and why a fresh chat is cheaper.
- eval/README.md: says where the results are when you use the starter kit, which leaves them out.
- eval/runners/run_cli.py: a comment no longer names the author's own folder.
- ops-starter is now built from this folder.

Coming from ops-starter 1.0.0 (7 Dec 2026), which had six working files, plus principles.md and an example:
- instructions.md became AGENTS.md, the rules every AI reads first;
- principles.md is gone as a page: each working file now opens with the idea behind it, testing has its own page (eval/README.md), and the rest is in the [owned-portable-system](https://github.com/simplymartinops/owned-portable-system) repository's method page;
- example/ became examples/little-ember-bakehouse/, now with four more made-up businesses beside it.

Your own copy of 1.0.0 keeps working. To move, copy your facts.md, tasks.md, rules.md, lessons.md and checklist.md into the new kit; they keep the same jobs. Move your business's name from instructions.md into facts.md, under 'People and roles' (or into the business's own AGENTS.md if it has its own folder), and give each task in tasks.md an owner.

## 0.2.1 · 8 Dec 2026
Results only; the rules and skills are unchanged.
- eval/results: ChatGPT (Codex CLI, gpt-6-luna) and Gemini (Antigravity CLI) answered the frozen test set through their own apps, graded blind like the others. Gemini is partial (11 of 18 sessions; the rest after its free limit resets). Grok was not run. See summary.md, "Outside AIs through their own apps".
- eval/runners: run_cli.py, the runner for agent apps' command lines; run_cli.md filled in for each app.
- using-any-ai.md: the app-by-app table, each row checked on the app on 8 Dec 2026.

## 0.2.0 · 8 Dec 2026
Adds what a review of the author's own working system (8 Dec 2026) found that 0.1.0 lacked. Finding numbers are that review's.

Added:
- AGENTS.md: name the exact target before acting, and ask which when a request could mean more than one (F03); look a question up in the files before asking the owner (F08); one customer's matter at a time (F13); a twice-yearly review of whether each file and skill should still exist, with removal only by test (F60).
- facts.md: how sure a source is travels with the fact, and a claim is never softened into vaguer words (F05).
- lessons.md: the two kinds of lesson, pointing to AGENTS.md section 6 (F10).
- approvals.md: a fingerprint of the approved file, short rows with the detail in a dated file, and an archive for old rows (F20).
- templates/decision-record.md: recorded the same day; a later record governs (F21).
- templates/run-sheet.md: an optional cost budget with readings (F24).
- skills/wrap-up: check each write by fingerprint and write again if it differs (F34).
- using-any-ai.md: a small local model is never the only reader of anything a customer relies on and never sees customers' records (F61); download and install checks (F63).
- advisor.md: the current wording: concern at the end for work that is cheap to undo, look at every angle, "I'll check", check for gaps before saying it's done (F70, F71).
- eval/README.md: how to test your own setup: a test set written first, with and without the files, blind grading, know the noise, old against new, measured removal, invented records only, real size, auditing the instructions themselves (F50 to F54, F57 to F59).
- The blank business template (templates/new-business/) carries the same facts.md, lessons.md and approvals.md as the root.

Left for later:
- F79 (switch tools safely): its home is the public method page, not this folder.
- Every finding the review graded medium (F11, F16 to F19, F22, F26, F29, F30, F32, F33, F37 to F39, F41, F42, F45, F47 to F49, F55, F56, F62, F64 to F69, F72, F74 to F77, F80, F81): kept small on purpose; several are already here in other words (for example F16, F17, F18, F26, F33, F41).
- F14 (customer records through an AI with written permission) is not added: OPS keeps customers' records out of the files and chats entirely, which is stricter.

## 0.1.0 · 8 Dec 2026
The first version of OPS core.
- AGENTS.md: the operating rules any AI reads first, including one shared tasks.md and a handoff/ folder for several AIs.
- Blank working files at the root, and a blank business folder in templates/new-business/.
- 14 skills in the Agent Skills format.
- Templates: run sheet, decision record, audit report, new business.
- Five made-up example businesses in examples/.
- tools/public_scan.py: checks a folder for words that must never be published.
- using-any-ai.md, advisor.md, and an empty eval/ folder.

## ops-starter 1.0.0 · 7 Dec 2026
The first release of the starter, before it was rebuilt from OPS core.
- Six template files: instructions.md, facts.md, tasks.md, rules.md, lessons.md and checklist.md, each opening with why it exists.
- A filled-in example for a made-up bakery, in example/.
- principles.md: the engineering ideas behind the files, in plain words.
- README with a three-step quickstart.
