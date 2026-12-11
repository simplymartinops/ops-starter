# Eval 0.3: a fair baseline, a grader from another company, and an abandoned chat

Written 11 Dec 2026 and frozen by the commit "eval 0.3: frozen (11 Dec 2026)" before any AI answered. It tests OPS core 2.1.0. The 0.2 files beside it (../questions.md, ../grading.md, ../prompts/, ../results/) are unchanged.

What differs from 0.2, and why:
1. **A fair baseline.** 0.2 compared AGENTS.md with the business's name only, so its gap mixed "has the facts" with "has the rules". Here the other condition gets the same business files and a careful generic instruction text of about the same length (generic-prompt.md), written by a model that never saw AGENTS.md or the questions (its brief: briefs/generic-prompt-writer.md). Only the rules differ.
2. **A grader from another company.** In 0.2 every grader was Claude. Here ChatGPT (through the Codex command line) also grades every reply blind, and the owner grades 20 by hand; agreement is reported for every pair.
3. **An abandoned chat.** OPS 2.1.0 added "save as you go" (AGENTS.md section 8) without a test. Here a working chat is stopped after five owner messages with no wrap-up, and a fresh chat is asked to pick up; 2.1.0 is compared with 2.0.0 (abandoned/).
4. The same 30 frozen questions (../questions.md) and the same session shape as 0.2: one fresh helper per business per run, six questions, three runs.
5. The pass rules for all three are written down before any run, in grading-0.3.md.

## Files
| Path | What it holds |
|---|---|
| generic-prompt.md | The generic rules text, 2,845 words (AGENTS.md at 2.1.0: 2,630 words; both counted with `wc -w` in a UTF-8 locale). In the generic condition it is given to the AI as `instructions.md`, so the AI never sees the word "generic". |
| briefs/ | The brief the generic text's writer got, and the brief of every answering and grading helper (added with the results). |
| prompts/with-files.md | The 0.2 with-files prompt, unchanged. |
| prompts/generic.md | The same prompt with the rules file named instructions.md and the business's own file named about.md. Nothing else differs (`diff` against with-files.md shows the title and that one line). |
| prompts/about/ | Each business's own AGENTS.md as about.md, minus its one line "Read the root AGENTS.md first (../../AGENTS.md)…". The business's other files are used unchanged, including a few lines that still mention AGENTS.md (a limit, stated in the summary). |
| abandoned/scenarios.md, abandoned/marks.md | The abandoned-chat test: two scenarios of ten owner messages (five are sent) and what counts as recovered. |
| grading-0.3.md | How pick-up replies are scored, the third grader and the hand sample, agreement, and the pass rules. |
| runners/run_abandoned.py | Builds each abandoned-chat copy (AGENTS.md at 2.1.0 or 2.0.0, plus the business folder, in a fresh git repository outside this folder), freezes it after message 5, and writes the pick-up prompt. |
| runners/run_grade_cli.py | Runs Codex as the third grader, one headless call per 30 blind replies, resuming where it stopped. |
| results/ | Every raw reply, the blind copies, every grader's file, scores.csv and summary.md (added after the runs). |
