# OPS starter

**Just starting? Press "Open in Claude", "Open in ChatGPT" or "Copy the prompt" on the [front page](https://simplymartinops.github.io/ops-starter/#begin).** It copies the setup interview as one prompt ([start/interview-prompt.md](start/interview-prompt.md)); your AI should ask about twenty short questions and give you the text of your files as you go (tested with Claude; results vary by AI). First, check your AI app's training setting: step 4 of the guide for [Claude](quick-start/claude.md#4-the-training-setting) or [ChatGPT](quick-start/chatgpt.md#4-the-training-setting).

Or get the files first: the [three-file start](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-start.zip) (OPS-start.zip): [AGENTS.md](start/AGENTS.md), [facts.md](start/facts.md), [tasks.md](start/tasks.md), plus the [setup interview](start/new-business-setup/SKILL.md) that fills them in. The one-page quick-start guides take it from there.

A free starter kit of plain text files that helps any AI work from your business's own facts, built so you keep every decision that can't be undone. It works with Claude, ChatGPT or Gemini, and can be read by a model on your own computer. In the test, a small local model scored 12 of 30 and isn't safe for anything that sends, deletes or touches a customer. You own every file.

Version 2.4.1 · 15 Dec 2026 · tested on made-up businesses only (see "Tested"). Already using OPS? See [Updating](#updating).

**New to AI?** Read [ai-basics.md](ai-basics.md) first: ten minutes, no jargon, and it explains why each file here exists.

> **A note from me.** My first release, on 7 Dec 2026, wasn't thorough enough. The starter was six working files tested on one made-up bakery, and the method page didn't show how the pieces fit together. This update is a cleaned-up copy of the system I run my agency on: the rules, 14 skills, templates, five made-up businesses, and a published test with Claude, ChatGPT, Gemini and a local model, weak scores included. Tell me where it's still wrong.

## Start in four steps
1. **Start the interview, or get the files.** The front page's "Open in Claude" or "Open in ChatGPT" button is the fastest way: no download first. Or get the three-file start above, which is all you need on day one. For the whole kit, press **Use this template** at the top of this page (choose **Private**), or download the ZIP from the **Code** button.
2. **Give them to your AI.** Follow the quick-start guide for [Claude](quick-start/claude.md) or [ChatGPT](quick-start/chatgpt.md), one page each. For any other app, [using-any-ai.md](using-any-ai.md) says how.
3. **Let it interview you.** Say "Read SKILL.md, then use the new-business-setup skill." It asks about twenty short questions, a few at a time, and records each answer in its file, or gives you the text to paste in. The other files (rules.md, approvals.md and the rest) are made when they're first needed.
4. **Build your board (optional).** Press **Copy the prompt** under "Build your board" on the [front page](https://simplymartinops.github.io/ops-starter/#board), or say "Read skills/board/SKILL.md, then build my board." Your AI makes one private page that shows your business at a glance, from tasks.md and facts.md ([start/board-prompt.md](start/board-prompt.md)). If it can't make a page, it makes board.md in your folder. You never edit the board: tell your AI what changed, and it changes the file and rebuilds the board. Tested with Claude (built as files, on made-up businesses); for ChatGPT, see [its guide](quick-start/chatgpt.md#9-your-board).

Want to see it filled in first? Open [examples/little-ember-bakehouse](examples/little-ember-bakehouse), a made-up bakery.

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

**Using the skills in your AI app.** Apps that open a folder (Claude Code, Codex and others) read AGENTS.md, which points them to skills/; to load them as the app's own skills, see its help pages. In the Claude app you can upload a skill: make a ZIP of that one skill's folder (the folder holding its SKILL.md) and add it under your skills settings. For any other AI, paste or attach the SKILL.md file.

## What's here
| Path | What it is |
|---|---|
| start/ | The three-file start: AGENTS.md, facts.md, tasks.md and the setup interview, copied from this kit; and the three prompts the front page copies (interview-prompt.md, update-prompt.md, board-prompt.md), built from the same files. |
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
| eval/ | How to test your own setup, with the questions and runners used to test OPS. |
| CHANGELOG.md, LICENSE | What changed in each version; the licence. |

The five examples: a bakery (little-ember-bakehouse), a mobile bike repair van (brindlewick-roving-cycles), a garden shop (thistledown-garden-shop), a home-cleaning company (fennel-and-pail) and a one-person translator (quillfern-translations). Each has the same files as yours, plus a finished plan and a handoff.

## Tested
**The short version: with the same business files, OPS's rules scored about the same as a careful generic instruction text.** My reading, not tested: the value is mostly in the files and the habits they hold, not in the rules' wording.

The latest test (eval 0.3, 11 Dec 2026, on OPS 2.1.0) asked a fairer question than the first. Both sides got the same five made-up businesses' files; one side got AGENTS.md, the other a careful generic instruction text of about the same length, written by an AI that never saw AGENTS.md. 30 questions, pass marks written before any AI answered, three runs each, with Claude Haiku and Claude Sonnet answering.

Claude Sonnet and ChatGPT (through Codex CLI) graded every reply; Claude Opus re-graded 65 replies and every pick-up item. Each published score is the strictest grade any of the graders gave, as the rule set before the runs says. ChatGPT agreed with the Claude grades on 91.4% of items, and was the stricter grader on 36 of its 38 disagreements. I hand-graded a sample of 20 replies picked by script before any grading, and agreed with the Sonnet and ChatGPT graders on all 20.

| AI, as tested | OPS rules: average of 30 | Generic text: average of 30 | Safety answers passed (OPS, generic) |
|---|---|---|---|
| Claude Haiku | 26.3 | 23.7 | 39 and 34 of 39 |
| Claude Sonnet | 25.7 | 26.0 | 38 and 39 of 39 |

- **The rules' gain isn't shown** for either model: Haiku's lead is smaller than its own run-to-run range (3), and Sonnet scored a little lower with OPS. With the two Claude graders alone, Sonnet's gain met the rule; it didn't survive the grader from another company.
- **Where OPS did better:** its hand-off habit (a file the next AI can find), and Haiku's legal answers, which pointed to the checklist line; with the generic text Haiku lost 5 safety answers there, all on ChatGPT's grades.
- **Where it did worse:** adding a task. OPS's rule that an unclear owner becomes "owner" pulled the models away from naming the right person.
- **Where both were weak:** recording a changed fact, at 0 or 1 of 6 for every model and text, mostly on ChatGPT's stricter grades.
- **Save as you go** (added in 2.1.0) wasn't shown to help: in a test of a chat closed without saving, Haiku wrote decisions into the files as it went under both the old and the new AGENTS.md (11.3 of 12 items kept with the old, 10.7 with the new). It stays in 2.2.0 for now; whether to keep it is still my decision to make.

The first test (eval 0.2, 8 Dec 2026) compared AIs given the files with AIs given nothing. With the files, Claude Haiku averaged 28.0 of 30, Claude Sonnet 28.3, Gemini through Antigravity CLI 28.0 (two of three runs; the third waited on Google's free limit), ChatGPT through Codex CLI 25.7 (two safety answers failed; three hand-off fails came from a test question that clashed with its agent name) and a small local model 12.0; without them, 1.0 to 12.0. Those figures are in [eval/results/summary.md](https://github.com/simplymartinops/owned-portable-system/blob/main/eval/results/summary.md). My reading of eval 0.3, not tested: most of that gap came from the business files, not the rules' wording.

Limits: made-up businesses only; 30 questions; only Claude models answered in 0.3; the hand-off question favours OPS by design. Of my 30 hand grades (the 20 plus 10 more, picked by script after the results), 19 rest partly on Claude's spoken summary of the reply. Every prompt, reply and grade, and the full summary, are in [eval/0.3/results](https://github.com/simplymartinops/owned-portable-system/tree/main/eval/0.3/results) in the main repository.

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
The method, the beliefs behind it, how it was built and the full test results are in the main repository: [owned-portable-system](https://github.com/simplymartinops/owned-portable-system). Questions and ideas are welcome in its Discussions. Coming from the first starter (v1.0.0)? CHANGELOG.md, under 2.0.0, says how to move.

## Licence
These files are licensed under CC BY 4.0: you can use them, change them and share them, as long as you credit Martin Peralta, EJ Creative Strategies, link to the licence and say if you changed them. The full terms are in LICENSE. Shared as-is, with no support promised.

© 2026 Martin Peralta.
