# The principles behind the files

Each file in this starter rests on an idea from software engineering. Here is each one in plain words: what it means, why it matters to a small business, and which file uses it. The links go to where you can read more. None of these sources has reviewed or endorsed OPS.

## Single source of truth
**What it means:** every piece of information is kept and changed in one place only, and everything else points to that place. ([Wikipedia](https://en.wikipedia.org/wiki/Single_source_of_truth))
**Why it matters:** when your hours sit on the website, in a notes app and in your head, sooner or later one is wrong, and your AI may pick the wrong one.
**Used in:** facts.md.

## Separation of concerns
**What it means:** split a complicated job into parts that each handle one thing, so you can deal with them one at a time. The term is thought to come from computer scientist Edsger W. Dijkstra, in 1974. ([Wikipedia](https://en.wikipedia.org/wiki/Separation_of_concerns))
**Why it matters:** facts, tasks, rules and lessons change at different speeds. Kept apart, each file stays short enough to read.
**Used in:** the file set itself; tasks.md is kept apart from facts.md.

## Version control
**What it means:** a system that records every change to a set of files over time, so you can go back to any earlier version. ([Pro Git](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control))
**Why it matters:** when your AI, or you, changes a file and gets it wrong, you can see what changed and undo it.
**Used in:** the whole starter if you keep your copy on GitHub; CHANGELOG.md records what changed in each release. A simpler habit works too: save a dated copy of the files before big changes.

## Human in the loop
**What it means:** a system that needs a person to take part in how it works. ([Wikipedia](https://en.wikipedia.org/wiki/Human-in-the-loop))
**Why it matters:** an AI can draft a hundred messages a minute. The ones that go out to customers, cost money or can't be undone should wait for you.
**Used in:** rules.md and instructions.md.

## Test before you trust
**What it means:** check something against a real source, or try it on a small case, before you rely on it.
**Why it matters:** an AI can sound sure and still be wrong, and so can a rule you half remember. A checked line, with its source and date, is something you can act on.
**Used in:** checklist.md, and the "That's not in my files" rule in instructions.md.

## Vendor lock-in and portability
**What it means:** lock-in is when leaving a supplier would cost so much that you're stuck with it. Portability is the opposite: you can take your things and go. ([Wikipedia](https://en.wikipedia.org/wiki/Vendor_lock-in))
**Why it matters:** your notes, rules and lessons are worth more over time. If they live only inside one app, that app owns your memory.
**Used in:** every file. They're plain text, so you can move them to another AI, or keep them with no AI at all. The idea of owning your data while still using the cloud is set out in the [local-first software](https://www.inkandswitch.com/essay/local-first/) essay (Ink & Switch, 2019).

## Keep it simple
**What it means:** simplicity is a goal in its own right. The idea is often called KISS, from "keep it simple, stupid". ([Wikipedia](https://en.wikipedia.org/wiki/KISS_principle))
**Why it matters:** a system you stop using because it's too much work helps no one. Six short files beat sixty.
**Used in:** the size of this starter. Add a file only when a real need shows up.

## Blameless post-incident review
**What it means:** after something goes wrong, look at what in the process let it happen, not at whose fault it was. ([Google's Site Reliability Engineering book, "Postmortem Culture"](https://sre.google/sre-book/postmortem-culture/))
**Why it matters:** if mistakes get people blamed, people hide them, and hidden mistakes repeat.
**Used in:** lessons.md.
