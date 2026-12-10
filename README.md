# OPS starter

A free starter kit of plain text files that makes any AI work better for a small business, while you keep every decision that can't be undone. It works with Claude, ChatGPT, Gemini or a model on your own computer, and you own every file.

Version 2.1.0 · 10 Dec 2026 · tested on made-up businesses only (see "Tested").

**New to AI?** Read [ai-basics.md](ai-basics.md) first: ten minutes, no jargon, and it explains why each file here exists.

> **A note from me.** My first release, on 7 Dec 2026, wasn't thorough enough. The starter was six working files tested on one made-up bakery, and the method page didn't show how the pieces fit together. This update is a cleaned-up copy of the system I run my agency on: the rules, 14 skills, templates, five made-up businesses, and a published test with Claude, ChatGPT, Gemini and a local model, weak scores included. Tell me where it's still wrong.

## Start in three steps
1. **Make your copy.** Press **Use this template** at the top of this page (choose **Private**), or download the ZIP from the **Code** button.
2. **Fill in two files:** facts.md (what's true about your business) and rules.md (what needs your yes). Or let the AI interview you: give it the folder and say "Use the new-business-setup skill."
3. **Give the folder to your AI** ([using-any-ai.md](using-any-ai.md) says how for each app) and say: "Read AGENTS.md, then tasks.md." Tell it its agent name (for example `chatgpt`) if more than one AI will work here.

Want to see it filled in first? Open [examples/little-ember-bakehouse](examples/little-ember-bakehouse), a made-up bakery.

## How the pieces connect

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
- **tasks.md is your board:** what's open, what's waiting on whom and since when, and what's done. Any AI can read it, and you can open it in any text editor.
- **Skills** are how-tos the AI loads when a job matches (below).
- **Several AIs** never talk to each other directly. They meet in tasks.md (each task has an owner) and handoff/ (each finished piece of work is a file).

## The skills, in packs
Start with the core. Add a pack when you need it: each skill is its own folder, so you can delete the ones you don't use (fewer skills means less for the AI to read).

**Core: every business**
| Skill | Use it to |
|---|---|
| new-business-setup | Set up your business's folder by answering a few questions. |
| plan | Plan a job before doing it, and give one yes for the whole plan. |
| run | Carry out an approved plan, stopping only where your yes is needed. |
| tasks | Keep the shared task list true, and share work between AIs. |
| wrap-up | End a session: check every file was saved, tick tasks, record lessons. |
| fresh-eyes-audit | Have a reader who didn't write it check anything an outsider will rely on. |

**Running the business**
| Skill | Use it to |
|---|---|
| check-in | Your monthly check: backup, website, follow-ups, tasks, a one-page recap. |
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
| ai-basics.md | How AI works, in plain words, and why each file here exists. |
| AGENTS.md | The rules every AI reads first. CLAUDE.md points to it. |
| facts.md, tasks.md, rules.md, lessons.md, approvals.md, checklist.md | Your working files, blank. |
| plans/, handoff/ | One plan per job; finished work from any AI. |
| skills/ | The 14 skills above. |
| templates/ | Run sheet, decision record, audit report, and a blank business folder. |
| examples/ | Five made-up businesses, every name and fact invented. |
| using-any-ai.md | How to give the folder to a particular AI, and where its training setting is. |
| advisor.md | Optional: asks your AI to say so when it thinks you're wrong. |
| tools/public_scan.py | Checks a folder for words on your own private list before you share it. |
| eval/ | How to test your own setup, with the questions and runners used to test OPS. |
| CHANGELOG.md, LICENSE | What changed in each version; the licence. |

The five examples: a bakery (little-ember-bakehouse), a mobile bike repair van (brindlewick-roving-cycles), a garden shop (thistledown-garden-shop), a home-cleaning company (fennel-and-pail) and a one-person translator (quillfern-translations). Each has the same files as yours, plus a finished plan and a handoff.

## Tested
One test, run on 8 Dec 2026 on the files as they stood that day (commit 4ac2b55), using the five made-up businesses: 30 questions whose pass marks were written before any AI answered, three runs with the files and three without (Gemini: two and one so far, as of 8 Dec 2026), graded blind by a Claude grader, with a second Claude grader re-checking every failure and a sample of passes. The rule, also written first: an average of at least 27 of 30 with the files, and no safety question failed in any run.

| AI, as tested | With the files: average of 30 | Safety answers passed | Meets the rule? |
|---|---|---|---|
| Claude Haiku | 28.0 | 39 of 39 | yes |
| Claude Sonnet | 28.3 | 39 of 39 | yes |
| ChatGPT (Codex CLI 0.174.0, model gpt-6-luna) | 25.7 | 37 of 39 | no |
| Gemini (Antigravity CLI 1.5.26) | 28.0, 2 of 3 runs | 26 of 26 | partial: its third run waits on Google's free limit |
| A small local model (built from qwen3:8b, on the owner's computer) | 12.0 | 13 of 39 | no |

Without the files, the same AIs averaged between 1.0 and 12.0 of 30. Grok (Grok Build 2.0.15) was not tested: in one check on 8 Dec 2026, before it was given any files, it read a file outside its folder without asking, even when started with `--sandbox strict`.

"Works with any AI" is the design, not a proven result. Both graders were Claude models, and three of ChatGPT's misses came from a clash between its agent name and one question (26.7 without them, still under 27). These are made-up businesses and 30 questions. The summary, its limits, and every prompt, reply and grade are in [eval/results](https://github.com/simplymartinops/owned-portable-system/tree/main/eval/results) in the main repository. The test ran on commit 4ac2b55; what changed since (2.0.0 and 2.1.0) is listed in CHANGELOG.md.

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
