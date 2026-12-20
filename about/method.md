# OPS: the method

*Copied here on 20 Dec 2026 (OPS 2.5.0) from owned-portable-system, the first OPS repository, now archived, which keeps its earlier copy. Changed since: its links.*

OPS stands for Owned Portable System. It has five steps. The first three are the heavy, one-time build; the last two are the light, ongoing running.

1. **Assess.** Learn how the business actually operates: what it already has, what's missing, where the gaps are.
2. **Consolidate.** Map every tool and job it relies on, and show how the same results fit on one platform the owner controls and can export from. Switch tools safely: retire an old tool only after the new one is built, the data is imported, both have run side by side for two weeks and an export is kept. (A rule I've written down; not yet tested.)
3. **Encode.** Capture the processes and automate the tedious work, so the human work gets easier. Most of it is plain automation; AI fills the gaps, and a human stays at the helm.
4. **Transfer.** Hand over a system built for the business, and teach the owner to run it. Once the work is paid for, everything is theirs, and they can leave whenever they want. If they later move to another tool, the same switch-safely rule applies.
5. **Sustain.** Optional support that keeps the system healthy without taking it back.

Transfer is the step I care most about: an owner should be free to leave with everything.

## Owned and portable
The context your AI works from (your facts, rules, tasks and lessons) lives in plain files you own. So any AI tool that can read files can use it, and it outlasts any one tool. If the tool you use today went away, you could point another one at the same files, after checking how well it follows them, and pick up where you left off.

## Where the ideas come from
None of the steps is new on its own, and each one has a name elsewhere:
- **Transfer** follows the [build-operate-transfer](https://en.wikipedia.org/wiki/Build%E2%80%93operate%E2%80%93transfer) model from infrastructure projects, and later IT outsourcing: build a capability, run it, then hand full ownership to the client. Here the owner can leave at any time, not only at the end of a term.
- **Encode** borrows from business operating systems like EOS, which writes down a company's core processes, and from Michael E. Gerber's The E-Myth Revisited, which tells owners to work on their business, not just in it. Here the processes become automations and AI instructions, not a binder.
- **Owned and portable** comes from [local-first software](https://www.inkandswitch.com/essay/local-first/) (Ink & Switch, 2019): "You own your data, in spite of the cloud."
- **How the AI is set up** is [context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), which Anthropic calls the natural progression of prompt engineering. In my words: less about the right words in a prompt, more about everything the AI is given to work with.

What I've done is put them together for small businesses, with AI doing the work and a person making the calls.
