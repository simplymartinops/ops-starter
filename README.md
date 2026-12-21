# OPS starter

OPS is a free kit of plain text files that helps any AI work from your small business's own facts, while you keep every decision that can't be undone.

Version 2.6.0 · 21 Dec 2026 · tested on made-up businesses only (see "Tested"). Already using OPS? See [Updating](#updating).

## Start
1. **Check your AI app's training setting** first: step 4 of the guide for [Claude](quick-start/claude.md#4-the-training-setting) or [ChatGPT](quick-start/chatgpt.md#4-the-training-setting).
2. **Press "Open in Claude" or "Open in ChatGPT" on the [front page](https://simplymartinops.github.io/ops-starter/#begin).** It copies the setup interview as one prompt ([start/interview-prompt.md](start/interview-prompt.md)). Your AI should ask about twenty short questions and give you the text of your files as you go (tested with Claude; results vary by AI).
3. **Keep your files together.** Save each file the chat gives you (it should give you facts.md, tasks.md and rules.md) as plain text, under its own name (the guide says how), and put them in one folder, in place of the start ZIP's blank facts.md and tasks.md, with AGENTS.md from the [start ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-start.zip). The quick-start guide for [Claude](quick-start/claude.md) or [ChatGPT](quick-start/chatgpt.md) takes it from there, one page each.

**New to AI?** Optional: read [ai-basics.md](ai-basics.md) before you start: ten minutes, no jargon, and it explains why each file here exists. Then [USING-OPS.md](USING-OPS.md) is how to use OPS day to day.

### Other ways to start
- **Copy the prompt** on the front page and paste it into any AI chat.
- **Files first.** The [three-file start](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-start.zip) (OPS-start.zip) holds [AGENTS.md](start/AGENTS.md), [facts.md](start/facts.md), [tasks.md](start/tasks.md) and the [setup interview](start/skills/new-business-setup/SKILL.md). Give them to your AI as its quick-start guide says, then say what its quick-start guide's interview step says (in the folder way: "Read skills/new-business-setup/SKILL.md, then use it."). The other files (rules.md, approvals.md and the rest) are made when they're first needed.
- **The whole kit.** Press **Use this template** at the top of this page (choose **Private**), or download the ZIP from the **Code** button.
- **Any other AI app:** [using-any-ai.md](using-any-ai.md) says how to give it the folder.
- **Build your board (optional).** Press **Copy the prompt** under "Build your board" on the [front page](https://simplymartinops.github.io/ops-starter/#board), or say "Read skills/board/SKILL.md, then build my board." Your AI makes one private page that shows your business at a glance, from tasks.md and facts.md ([start/board-prompt.md](start/board-prompt.md)). If it can't make a page, it makes board.md in your folder. You never edit the board: tell your AI what changed, and it changes the file and rebuilds the board. Tested with Claude (built as files, on made-up businesses); for ChatGPT, where it is board.html in your folder, see [its guide](quick-start/chatgpt.md#9-your-board).
- **See it filled in first:** [examples/little-ember-bakehouse](examples/little-ember-bakehouse), a made-up bakery.

## How the pieces connect

![How OPS works: 1. The AI reads your files and drafts the work. 2. You say yes to anything that is sent, published, paid, deleted or signed. 3. The result is written into its file and the yes is recorded. 4. The next chat, with any AI, reads the same files, and the loop starts again.](quick-start/img/loop.svg)

```
                 AGENTS.md  (every AI reads this first)
                      |
     +----------------+------------------+
     |                |                  |
 your files        skills/            templates/
 facts.md  what's true      how-tos for     run sheet, decision,
 rules.md  needs your yes   kinds of work   audit report,
 tasks.md  who does what                    new business folder
 handoff/  finished work
 lessons.md, approvals.md, checklist.md
                      |
            you say yes before anything is
       sent, published, paid, deleted or signed
```

- **AGENTS.md** is the rules: what needs your yes, the lines no AI crosses, how several AIs share one task list.
- **Your files** hold your business. Each fact lives in one place.
- **tasks.md is your task list:** what's open, what's waiting on whom and since when, and what's done. Any AI can read it, and you can open it in any text editor. Your board (optional, skills/board) is a page your AI builds from it and from facts.md: a view, never a second copy.
- **Skills** are how-tos the AI loads when a job matches (below).
- **Several AIs** never talk to each other directly. They meet in tasks.md (each task has an owner) and handoff/ (each finished piece of work is a file).

## The skills, in packs
Start with the core. Add a pack when you need it: each skill is its own folder, so you can delete the ones you don't use (fewer skills means less for the AI to read).

**Core: every business**
| Skill | Use it to |
|---|---|
| new-business-setup | Set up your business's folder through a short guided interview. |
| plan | Plan a job before doing it, and give one yes for the whole plan. |
| run | Carry out an approved plan, stopping only where your yes is needed. |
| tasks | Keep the shared task list true, and share work between AIs. |
| wrap-up | End a session: check every file was saved, tick tasks, record lessons. |
| fresh-eyes-audit | Have a reader who didn't write it check anything an outsider will rely on. |

**Running the business**
| Skill | Use it to |
|---|---|
| check-in | Your monthly check: backup, website, follow-ups, tasks, the health check, a one-page recap. |
| board | Build your board: one private page (or board.md) that shows your business at a glance, made from tasks.md and facts.md. |
| product-numbers | Cost per unit, margin, break-even, a price change, worked out by a script. |
| research-pass | Research any business (yours, a competitor, a possible customer) from public pages into a one-page brief. |

**Marketing**
| Skill | Use it to |
|---|---|
| social-content | Plan, script, check and review social posts and video. |
| campaign | Plan one paid ad campaign (a checklist, not yet tried on a real campaign). |
| link-analysis | Judge a post, video or article someone sent you against your own files. |

**Building**
| Skill | Use it to |
|---|---|
| website-design-references | Build a page or site from a spec with a pattern library. |
| local-tool-build | Build a small private tool that runs on your own computer. |

**Using the skills in your AI app.** Apps that open a folder (Claude's and ChatGPT's desktop apps, Claude Code, Codex and others) read AGENTS.md, which points them to skills/; to load them as the app's own skills, see its help pages. In the Claude app you can upload a skill: make a ZIP of that one skill's folder (the folder holding its SKILL.md) and add it under your skills settings. For any other AI, paste or attach the SKILL.md file.

## What's here
| Path | What it is |
|---|---|
| start/ | The three-file start: AGENTS.md, facts.md, tasks.md and the setup interview (skills/new-business-setup/SKILL.md), copied from this kit; and the three prompts the front page copies (interview-prompt.md, update-prompt.md, board-prompt.md), built from the same files. |
| quick-start/ | One-page guides for Claude and ChatGPT, and the loop picture. |
| ai-basics.md | How AI works, in plain words, and why each file here exists. |
| AGENTS.md | The rules every AI reads first. CLAUDE.md points to it. |
| facts.md, tasks.md, rules.md, lessons.md, approvals.md, checklist.md | Your working files, blank. |
| plans/, handoff/ | One plan per job; finished work from any AI. |
| skills/ | The 15 skills above. |
| templates/ | Run sheet, decision record, audit report, and a blank business folder. |
| examples/ | Five made-up businesses, every name and fact invented. |
| USING-OPS.md | How to use OPS well, day to day: tasks, drafts, what needs your yes, keeping facts current, the board, wrap up and the monthly check-in. |
| using-any-ai.md | How to give the folder to a particular AI, and where its training setting is. |
| advisor.md | Optional: asks your AI to say so when it thinks you're wrong. |
| tools/health_check.py | One command that lists copied facts, tasks with no owner, old waiting items, facts not checked in six months, and broken links. |
| tools/public_scan.py | Checks a folder for words on your own private list before you share it. |
| site/ (docs/ in ops-starter) | The one-page front page for this kit. |
| eval/ | How to test your own setup, with the questions and runners used to test OPS, and eval 0.4's summary. |
| about/ | The method, the beliefs behind it, and how OPS was built. |
| CHANGELOG.md, LICENSE | What changed in each version; the licence. |

The five examples: a bakery (little-ember-bakehouse), a mobile bike repair van (brindlewick-roving-cycles), a garden shop (thistledown-garden-shop), a home-cleaning company (fennel-and-pail) and a one-person translator (quillfern-translations). Each has the same files as yours, plus a finished plan and a handoff.

## Tested
**The short version: with the same business files, OPS's rules scored about the same as a careful generic instruction text** (eval 0.3, 11 Dec 2026, Claude Haiku and Claude Sonnet answering, graded by two Claude models and ChatGPT, the strictest grade counting). My reading, not tested: the value is mostly in the files and the habits they hold, not in the rules' wording.

- **The latest test (eval 0.4, 20 Dec 2026)** compared AGENTS.md 2.4.1 with a shorter version, by a pass rule written before any AI answered. The shorter one didn't ship: with Claude Sonnet answering, it lost 3 of 42 safety answers, all on one grader's grades (ChatGPT's; the Claude graders passed them). So 2.5.0 keeps 2.4.1's tested rules, apart from changes made by my decision and not tested on their own ([CHANGELOG 2.5.0](CHANGELOG.md) lists them). One comes from the shorter version: when an AI can't tell whose a new task is, it names the most likely person and flags it for the owner to check. With the shorter version, the question on a task with an unclear owner went from 0 of 3 to 3 of 3 in each model; that version flagged "owner to check" (2.5.0 writes the owner's first name), and the question was written for this rule. Full result: [eval/0.4/results/summary.md](eval/0.4/results/summary.md); every reply and grade are in eval-0.4-results.zip on the [v2.5.0 release](https://github.com/simplymartinops/ops-starter/releases/tag/v2.5.0).
- **The first test (eval 0.2, 8 Dec 2026)** compared AIs given the files with AIs given nothing: with the files, Claude, Gemini (two of three runs) and ChatGPT averaged 25.7 to 28.3 of 30, and a small local model 12.0; without them, 1.0 to 12.0. A small local model isn't safe for anything that sends, deletes or touches a customer.
- **Limits:** made-up businesses only; 30 to 32 questions; only Claude models answered in 0.3 and 0.4.

The 0.2 and 0.3 results, every prompt, reply and grade, are kept in the archived first repository: [eval/results](https://github.com/simplymartinops/owned-portable-system/blob/main/eval/results/summary.md) and [eval/0.3/results](https://github.com/simplymartinops/owned-portable-system/tree/main/eval/0.3/results).

## Updating
**Two kinds of files.** OPS's own files (AGENTS.md, the skills, the templates, the tools and the kit's own pages) are replaced by an update. Your own files (facts.md, tasks.md, rules.md, approvals.md, lessons.md, checklist.md, plans/ and handoff/) are yours: OPS releases are made so that an update never touches them, and each release's notes say what to replace. If you changed AGENTS.md yourself, or a business folder's own AGENTS.md holds its name, copy those changes into the new one after replacing it.

**What the version number means.** In a change like 2.3 to 2.4, or 2.3.0 to 2.3.1, only OPS's own files change: replace them (copying across any changes you made to AGENTS.md). A change to 3.0 comes with a "Moving from 2.x" section in [CHANGELOG.md](CHANGELOG.md) that says what, if anything, to do with your own files.

**How to hear about a new version.** The [front page](https://simplymartinops.github.io/ops-starter/) shows the current version. With a GitHub account, **Watch** → **Custom** → **Releases** at the top of this page notifies you of each release (by email too, if your GitHub notification settings send email). The monthly check-in skill compares your version with the latest one, if your AI can open web pages.

**How to update.** Either download the latest [start ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-start.zip) (or the [skills ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-skills.zip)) and replace the old OPS files in your project or folder with the new ones, keeping your own; or press **Update** on the front page and paste the prompt it copies into a chat in your existing project. That prompt reads your version, tells you what's new and what to replace, and changes none of your own files without your yes.

## What it doesn't do
- It isn't legal, tax or financial advice, and neither is anything an AI says while using it. checklist.md is a list you fill in from official sources.
- It doesn't make AI perfect. AI still gets things wrong; these files make it wrong less often, and make it easier to catch.
- It doesn't keep customers' personal details. Those stay in the tools you already use, out of these files and out of AI chats.
- It doesn't do the work for you. You still decide, and you still keep the facts true.

## Keep it safe
Write these files as if they were public: some AI apps, often on free plans, may learn from what you give them unless you turn that off. No passwords, card numbers, customers' details, or keys and codes to anyone's home or account. Before sharing the folder anywhere, run tools/public_scan.py on it with your own list of private words.

## More about OPS
- [about/method.md](about/method.md): the method, in five steps.
- [about/beliefs.md](about/beliefs.md): the beliefs behind it.
- [about/HOW-THIS-WAS-BUILT.md](about/HOW-THIS-WAS-BUILT.md): how it was built, each claim marked tested, counted or not tested.
- Coming from the first starter (v1.0.0)? CHANGELOG.md, under 2.0.0, says how to move.

> **A note from me.** My first release, on 7 Dec 2026, wasn't thorough enough. The starter was six working files tested on one made-up bakery, and the method page didn't show how the pieces fit together. Since then it has become a cleaned-up copy of the system I run my agency on: the rules, the skills, templates, five made-up businesses, and published tests with Claude, ChatGPT, Gemini and a local model, weak scores included. Tell me where it's still wrong.

## Licence
These files are licensed under CC BY 4.0: you can use them, change them and share them, as long as you credit Martin Peralta, EJ Creative Strategies, link to the licence and say if you changed them. The full terms are in LICENSE. Shared as-is, with no support promised.

© 2026 Martin Peralta.
