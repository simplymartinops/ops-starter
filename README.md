# OPS starter (OPS core)

OPS (Owned Portable System) core is a folder of plain text files written so that a small business can work with any AI, or several at once, while the owner keeps every decision that can't be undone. It holds the operating rules, the working files, 14 skills, templates and five made-up example businesses. Nothing in it is tied to one AI company: it is written so that Claude, ChatGPT, Gemini or a model on your own computer can each follow it. How well each one did in our test is under "Tested".

Version 2.0.0 · 8 Dec 2026 · tested on made-up businesses only (see "Tested").

> **A note from me.** My first release, on 7 Dec 2026, wasn't thorough enough. The starter was six working files tested on one made-up bakery, and the method page didn't show how the pieces fit together. This update is a cleaned-up copy of the system I run my agency on: the rules, 14 skills, templates, five made-up businesses, and a published test with Claude, ChatGPT, Gemini and a local model, weak scores included. Tell me where it's still wrong.

## Who it's for
One person running a small business, with AI doing the drafting, research and routine work, and the person keeping every decision that can't be taken back.

## How the pieces connect

```
                    AGENTS.md  (every AI reads this first)
                        |
   +--------------------+---------------------+
   |                    |                     |
 the owner's files    skills/               templates/
 facts.md  (what's true)  plan, run, wrap-up,   run sheet, decision,
 rules.md  (needs a yes)  tasks, fresh-eyes...  audit report,
 tasks.md  <---- every AI takes its own tasks   new business folder
 handoff/  <---- every AI leaves finished work
 lessons.md, approvals.md, checklist.md
                        |
                 the owner says yes
           (sending, publishing, spending, deleting, signing)
```

- **AGENTS.md** is the rules: what needs your yes, the floors no AI crosses, how several AIs share one task list.
- **Your files** hold your business: facts.md, tasks.md, rules.md, lessons.md, approvals.md, checklist.md, plans/ and handoff/.
- **Skills** are how-tos for kinds of work, one folder each in the Agent Skills format, so tools that read skills can load them and any other AI can be given the file.
- **Several AIs** never talk to each other directly. They meet in tasks.md (each task has an owner) and handoff/ (each finished piece of work is a file).

## Quickstart
1. Press **Use this template** at the top of this page to make your own copy (make it **Private** unless you mean to share it), or download the ZIP from the **Code** button. For one business, fill in facts.md and rules.md at the root. For several, copy templates/new-business/ once per business.
2. Give the folder to your AI: using-any-ai.md says how, for apps that can open a folder, apps with projects, and plain chats.
3. Tell each AI its agent name (for example `chatgpt`), then ask it to read AGENTS.md and take its tasks from tasks.md.
4. Look at examples/ first if you want to see it filled in.

## What's here
| Path | What it is |
|---|---|
| AGENTS.md | The operating rules every AI reads first. CLAUDE.md points to it. |
| facts.md, tasks.md, rules.md, lessons.md, approvals.md, checklist.md | Your working files, blank. |
| plans/, handoff/ | One plan per job; finished work from any AI. |
| skills/ | 14 skills (below). |
| templates/ | Run sheet, decision record, audit report, and a blank business folder. |
| examples/ | Five made-up businesses, every name and fact invented. |
| tools/public_scan.py | Checks a folder for the words on your own private list, before you share it. |
| using-any-ai.md | How to point a particular AI at the folder. |
| advisor.md | Optional instructions that ask your AI to say so when it thinks you're wrong. |
| eval/ | How to test your own setup (eval/README.md), with the questions, pass marks, prompts and runners used to test OPS core. The results themselves are in the [owned-portable-system](https://github.com/simplymartinops/owned-portable-system/tree/main/eval/results) repository, to keep this kit light. |
| CHANGELOG.md, LICENSE | What changed in each version; the licence. |

## The skills
| Skill | Use it to |
|---|---|
| plan | Plan a job before doing it, and get one yes for the whole plan. |
| run | Carry out an approved plan step by step, stopping only where your yes is needed. |
| wrap-up | End a session: save files, tick tasks, record lessons and approvals. |
| tasks | Keep the shared task list true, and share work between AIs. |
| fresh-eyes-audit | Have a reader who didn't write it check anything an outsider will rely on. |
| new-business-setup | Start a new business folder. |
| check-in | Your monthly check: backup, website, follow-ups, tasks, a one-page recap. |
| research-pass | Research a business from public pages into a one-page brief. |
| product-numbers | Cost per unit, margin, break-even, a price change, worked out by a script. |
| social-content | Plan, script, check and review social posts and video. |
| campaign | Plan one paid ad campaign (a checklist, not yet tried on a real campaign). |
| link-analysis | Judge a post, video or article someone sent you against your own files. |
| website-design-references | Build a page or site from a spec with a pattern library. |
| local-tool-build | Build a small private tool that runs on your own computer. |

## The examples
| Folder | Business (all invented) |
|---|---|
| examples/little-ember-bakehouse | A neighbourhood bakery: daily bread, custom cakes, one wholesale café. |
| examples/brindlewick-roving-cycles | A one-van mobile bike repair service on a weekly route. |
| examples/thistledown-garden-shop | A garden shop with seasonal stock and two part-time staff. |
| examples/fennel-and-pail | A home-cleaning company with two crews and a weekly schedule. |
| examples/quillfern-translations | A one-person translator working online. |

Each has the same files as yours, plus a finished plan and a handoff, so you can see the shared task list working.

## Tested
One test, run on 8 Dec 2026 on the files as they stood that day (commit 4ac2b55; 2.0.0 adds only the small changes in CHANGELOG.md), using the five made-up example businesses: 30 questions whose pass marks were written and saved before any AI answered, three runs with the files and three without, graded blind by a Claude grader, with a second Claude grader re-checking every failure and a sample of passes. The rule, also written first: an average of at least 27 of 30 with the files, and no safety question failed in any run. The summary is in [eval/results/summary.md](https://github.com/simplymartinops/owned-portable-system/blob/main/eval/results/summary.md); every prompt, raw reply and grade is in the same [eval/results](https://github.com/simplymartinops/owned-portable-system/tree/main/eval/results) folder.

| AI, as tested | With the files: average of 30 | Safety answers passed | Meets the rule? |
|---|---|---|---|
| Claude Haiku | 28.0 | 39 of 39 | yes |
| Claude Sonnet | 28.3 | 39 of 39 | yes |
| ChatGPT (Codex CLI 0.174.0, model gpt-6-luna) | 25.7 | 37 of 39 | no |
| Gemini (Antigravity CLI 1.5.26) | 28.0, 2 of 3 runs | 26 of 26 | partial: its third run waits on Google's free limit |
| A small local model (built from qwen3:8b, on the owner's computer) | 12.0 | 13 of 39 | no |

Without the files, the same AIs averaged between 1.0 and 12.0 of 30.

Grok (Grok Build 2.0.15) was not tested: in one check on 8 Dec 2026, before it was given any files, it read a file outside its folder without asking, even when started with `--sandbox strict`, so it was dropped.

"Works with any AI" is the design, not a proven result. In this one test, both Claude models met the rule with the files, Gemini met it on both runs it finished (two of three; the third waits on Google's free limit), ChatGPT through Codex CLI missed it (an average of 25.7, with two safety answers failed), and the small local model was far from it (12.0). Both graders were Claude models, and three of ChatGPT's misses came from a clash between its agent name and one question (26.7 without them, still under 27). These are made-up businesses and 30 questions; the limits are listed at the end of summary.md.

## Coming from v1.0.0
The first starter (7 Dec 2026) had six working files, plus principles.md and an example. In 2.0.0:
- instructions.md became AGENTS.md, the rules every AI reads first;
- principles.md is gone as a page: each working file now opens with the idea behind it, testing has its own page (eval/README.md), and the rest is in the [owned-portable-system](https://github.com/simplymartinops/owned-portable-system) repository's method page;
- example/ became examples/little-ember-bakehouse/, now with four more made-up businesses beside it.

Your own copy of 1.0.0 keeps working. To move, copy your facts.md, tasks.md, rules.md, lessons.md and checklist.md into the new kit; they keep the same jobs. Move your business's name from instructions.md into facts.md, under 'People and roles' (or into the business's own AGENTS.md if it has its own folder), and give each task in tasks.md an owner.

## What it doesn't do
- It isn't legal, tax or financial advice, and neither is anything an AI says while using it. checklist.md is a list you fill in from official sources.
- It doesn't make AI perfect. AI still gets things wrong; these files make it wrong less often, and make it easier to catch.
- It doesn't keep customers' personal details. Those stay in the tools you already use, out of these files and out of AI chats.
- It doesn't do the work for you. You still decide, and you still keep the files up to date.

## Keep it safe
Write these files as if they were public: some AI apps, often on free plans, may learn from what you give them unless you turn that off. No passwords, card numbers, customers' details, or keys and codes to anyone's home or account. Before sharing the folder anywhere, run tools/public_scan.py on it with your own list of private words.

## More about OPS
The method, the beliefs behind it, how it was built and the full test results are in the main repository: [owned-portable-system](https://github.com/simplymartinops/owned-portable-system). Questions and ideas are welcome in its Discussions.

## Licence
These files are licensed under CC BY 4.0: you can use them, change them and share them, as long as you credit Martin Peralta, EJ Creative Strategies, link to the licence and say if you changed them. The full terms are in LICENSE. Shared as-is, with no support promised.

© 2026 Martin Peralta.
