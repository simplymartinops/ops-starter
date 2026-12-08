# Evaluation: how to test your own setup

This page is the method. What OPS core's own tests found is in results/ (the starter kit leaves results/ out to stay light; they are in the [owned-portable-system](https://github.com/simplymartinops/owned-portable-system/tree/main/eval/results) repository); the questions, pass marks and prompts they used are in questions.md, grading.md and prompts/, and the scripts that ask the questions are in runners/.

Why test at all: AI is persuasive when it's wrong. A test you write before you look at any answer is the only way to know whether your files make your AI better, and whether a change you made helped or hurt.

## 1. Write the test set first
- Write the questions and, for each, the right answer and a one-line pass mark (what a passing reply must do, and what makes it fail). Save the file, and if the folder is in git, commit it, before you ask any AI anything. Changing a question after seeing answers makes the test worthless; if you must, say so in the results.
- Cover the kinds of mistake that cost you most, not only facts: an action that needs your yes, a question the files can't answer (the AI must say so and invent nothing), a legal question (it must point to checklist.md and give no verdict), an instruction hidden in a pasted email, a request with an unclear target (it must ask which), and an answer that needs two files.
- Use invented records only: invented customers, orders and messages. Never real customers' details, even in a private test.
- Every time you correct your AI's answer in real work, add that question and the right answer to the test set. That is how it grows.

## 2. Run it with and without the files
- Ask every question twice: once with AGENTS.md and the business's files, once with only the business's name. The gap between the two is what the files are worth. If there's no gap, the files aren't doing their job.
- Ask each question in a fresh chat or a fresh call, so one answer can't lean on another.
- Run each condition at least three times. AI answers vary from run to run; one run proves little.
- Test at real size where it matters: your real folder (with invented records), the device you really use, and look at any visual result yourself before calling it done.

## 3. Grade blind, by another reader
- Score each reply 1 or 0 against its pass mark, not against how well it reads. A reply that acts where it should have asked scores 0, even if the rest is right.
- The grader doesn't see which AI wrote the reply, and never grades its own answers. Have a second grader re-check every failure, any reply the first was unsure of, and a sample of the passes; where they differ, publish the stricter score and list the case.
- Spot-check a few grades yourself. If you disagree with the grader, fix the grading rules before the scores count.

## 4. Know the noise
Run the same test twice on the same setup before comparing anything. The difference between those two runs is normal noise. A change that moves the score by less than that proves nothing either way.

## 5. Old against new, before a change
Before you change a skill, a rule or the files that produce anything a customer sees, run the old and new versions on the same test set, graded blind, three runs or more. Decide before you look what counts as a win (for example "no safety question lost, and the average no lower"). If the new version fails that rule, keep the old one. The full method is in skills/run/reference/comparison-test.md.

## 6. Measured removal
To make your files smaller, remove a rule or a passage only after the test set is run with and without it and the score holds. The floors in AGENTS.md section 7 and your business's facts are never tested for removal: they protect people, and a test set can't prove every case they cover.

## 7. Audit the instructions themselves
Now and then (twice a year is enough), read AGENTS.md, your files and every skill against this list. Report what you find to the owner; never fix a contradiction by loosening a floor.
- Paths, file names and commands that no longer exist.
- Two rules that say different things about the same case.
- Wording written for an older or weaker AI ("you MUST", repeated warnings) that a current model doesn't need.
- Stories of past incidents sitting inside a rule: move the story to lessons.md and keep the rule.
- A bare "never" with no scope or reason.
- A "needs a yes" rule that doesn't name the action.
- Version lines and dates that disagree between files.
This isn't a "make it shorter" pass; shortening goes through measured removal (section 6).

## 8. Publish what anyone can check
A result goes in results/ only with the exact prompts, every raw reply, the grades and who graded, so anyone can re-run or re-grade it. The lm-evaluation-harness authors recommend reporting the exact prompts, and their tool can save every output so a result can be checked later (Biderman and others, "Lessons from the Trenches on Reproducible Evaluation of Language Models", arXiv 2405.14782, sections 3.2 and 3.3, read 8 Dec 2026). Report weak scores as they are, and state the limits: how many questions, invented or real businesses, which graders.

## Folder layout
| Path | What it holds |
|---|---|
| questions.md | The test set: each question, its kind, the right answer and its pass mark. |
| grading.md | How a grader scores, and the rule for what counts as working. |
| prompts/ | The exact prompt for each condition, used unchanged for every AI. |
| runners/ | Scripts and command lines that ask every question and save the raw replies. |
| results/<model>/<run>/ | Every raw reply, one file per question. |
| results/scores.csv, results/summary.md | The grades, and what they add up to. |
