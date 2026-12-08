# OPS starter

A free starter for OPS, the Owned Portable System: six plain files you own that make your AI work better, plus a filled-in example and a page on the ideas behind them. They hold your facts, your tasks, your rules for what needs your yes, and the lessons you've learned, so your AI guesses less and you repeat yourself less. Each file says why it exists, and the reasons come from ideas in software engineering.

## Quickstart
1. Press **Use this template** at the top of this page to make your own copy, or download the ZIP (the **Code** button, then **Download ZIP**). If you already have the files, skip this step.
2. Fill in **facts.md** and **rules.md** for your business, and put your business's name in **instructions.md**. Start small: a few facts and the actions that need your yes are enough. Delete the {placeholder} lines you don't fill in. tasks.md, lessons.md and checklist.md can start empty; they fill up as you go.
3. Paste **instructions.md** into your AI's custom instructions or project instructions, and give it the other five files: upload them, or add them to the project's files, whichever your AI offers. If your AI can't keep files from one chat to the next, give them to it at the start of each chat, and paste back into your files any updated lines it gives you.

Then ask it something about your business. If the answer isn't in your files, it should say so instead of guessing.

## What's here
| File | What it's for |
|---|---|
| instructions.md | The one file you paste into your AI. It tells it to work from your files, to say when something isn't in them, and to ask before anything rules.md lists. |
| facts.md | One home for each fact about your business, with where it came from. |
| tasks.md | What's open, what's waiting on someone, and what's done. |
| rules.md | What needs your yes before the AI acts: sending, publishing, spending, deleting, signing. |
| lessons.md | What went wrong and what you changed, with no blame. |
| checklist.md | A blank list of rules you look up yourself from official sources. |
| principles.md | The engineering ideas behind the files, in plain words. |
| example/ | All six files filled in for Little Ember Bakehouse, a made-up bakery in a made-up town. Every name and fact in it is invented. |

## How to know it's working
Signs it's working, after a few weeks of use:
- fewer questions from your AI that your files already answer;
- less repeating yourself from one chat to the next;
- fewer mistakes going out, because the risky actions wait for your yes and each lesson is written down once.

If none of that happens, look at facts.md first: it may be thin or out of date.

## What OPS doesn't do
- It isn't legal, tax or financial advice, and neither is anything your AI says while using it. checklist.md is a list you fill in from official sources; it doesn't make anything "compliant" or "legal".
- It doesn't make AI perfect. AI still gets things wrong. These files make it wrong less often, and make it easier to catch when it is.
- It doesn't do the work for you. You still decide, and you still keep the files up to date.

## Keep your data safe
- Don't put customers' personal details, passwords or card numbers into an AI chat or into these files.
- Keep sensitive files out of any folder you share with an AI or with other people.
- If you keep your copy on GitHub (with **Use this template** or by uploading it later), make the repository **Private** unless you mean to share it.

## Known gaps
- It isn't a booking or customer system. Customer details stay out of AI chats on purpose, so keep appointments and contact details in the tool you already use, and let the AI draft messages with a blank for the name.
- If your AI can't keep files from one chat to the next, you carry the changes: it gives you updated lines, and you paste them into your files.
- The "Why this file exists" lines go to your AI along with the files. They're short, and it can ignore them.
- It has only been tested on made-up businesses so far, with the AI models named under Tested.

## Tested
The files are plain text, so you can give them to the AI you already use. Version 1.0.0 was tested on 7 Dec 2026 with two AI models, Claude Sonnet and Claude Haiku, using the made-up bakery: ten questions each, scored against answers written before the test. With the files, both answered all ten as expected, including saying "That's not in my files" and asking for a yes before sending or posting. Without the files, they got 1 and 2 of the ten. Apart from the small local model below, it hasn't been tested with other AI tools. A small model running on a laptop (qwen3:8b through Ollama, tested the same day) did much worse in one run with the files: 5 of the ten, and it once called the made-up bakery "compliant". If you use a small local model, check its answers closely.

## Further reading
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (Anthropic, 2025): what Anthropic calls the natural progression of prompt engineering, curating everything an AI is given to work with, not just the wording of a prompt. It also describes an AI keeping notes in files outside the chat and reading them back later.
- [Local-first software](https://www.inkandswitch.com/essay/local-first/) (Ink & Switch, 2019): an essay on owning your data while still using the cloud.
- [Build–operate–transfer](https://en.wikipedia.org/wiki/Build%E2%80%93operate%E2%80%93transfer) (Wikipedia): a way of delivering large projects in which one company builds and runs something for a set time and then hands it over. OPS borrows the hand-over: what's built ends up owned by you.
- [Postmortem Culture](https://sre.google/sre-book/postmortem-culture/) (Google's Site Reliability Engineering book): the blameless review of what went wrong that lessons.md is based on.
- principles.md links a source for each engineering idea it names.

None of these sources has reviewed or endorsed OPS.

## More about OPS
The method, the beliefs behind it and the instructions I use to make my own AI disagree with me are in the main repository: [owned-portable-system](https://github.com/simplymartinops/owned-portable-system). Questions and ideas are welcome in its Discussions.

## Licence
These files are licensed under CC BY 4.0: you can use them, change them and share them, as long as you credit Martin Peralta, EJ Creative Strategies, link to the licence and say if you changed them. The credit applies when you share the files, changed or not. The full terms are in LICENSE. Shared as-is, with no support promised.

© 2026 Martin Peralta.
