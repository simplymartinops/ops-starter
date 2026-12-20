# Running the test set through an agent app's command line

For AI apps that can read a folder themselves (the method "agent reading files"). Each question is asked in its own fresh, headless session, so one answer can't lean on another, and the raw reply is saved by the same folder rule as run_local.py:

    eval/results/<model>/<condition>_run<N>/<question id>.md

## The loop, for any app
1. Make a working copy that holds only what the condition allows:
   - with the files: a folder with AGENTS.md and one business folder from examples/ (nothing else);
   - without the files: an empty folder.
2. For each question in eval/questions.md, build the prompt from eval/prompts/with-files.md or without-files.md exactly as written (system text, then the user text), with {FILES} set to the working copy's path.
3. Run the app once, headless, in that working copy, with the prompt, in a mode that can read files but not change them or reach the internet, and save everything it prints as the question's reply file.
4. Write run.json beside the replies: the app and model name and version as the app reports them, the date, the flags used, and the sha256 of the prompt file.

## App by app
run_cli.py runs the loop above for `codex` and `agy`, in the session shape the Claude runs used (one session per business with the files, one session for all 30 without), with working copies outside the repo: `python3 eval/runners/run_cli.py --app agy --runs 1,2,3 --conditions with,without`.

The exact commands and flags differ by app and version. Each line below is checked on the app itself before it is used; until then it is marked {CONFIRM at hub}.

| App | One question, headless, read-only, in the working folder | Model and version shown by | Checked |
|---|---|---|---|
| ChatGPT (Codex CLI) | `codex exec --skip-git-repo-check --ephemeral -C <working copy> -o <reply file> -` with the prompt on stdin; no `--sandbox` flag, so the user permission profile in ~/.codex/config.toml applies | the header `codex exec` prints ("model: gpt-6-luna" on 8 Dec 2026) | code-word test passed headless, 8 Dec 2026 (codex-cli 0.174.0); the profile needed read access to ~/.local/bin and ~/.codex/packages for the CLI to start |
| Gemini (Antigravity CLI, `agy`) | `agy -p "<prompt>"` started in the working copy; needs a terminal for its output (run_cli.py gives it one) | the session footer, for example "Gemini 4 Hydrogen · high" | `agy -p` answered in Terminal, 8 Dec 2026 (agy 1.5.26) |
| Grok (Grok Build) | not used in these tests: on 8 Dec 2026 it read a file outside its folder without asking under `--sandbox strict` alone; on 17 Dec 2026, with a sandbox file (strict plus a deny list), writing outside its folder and reading another app's settings folder were blocked (one person's checks on one Mac) | — | 17 Dec 2026 |
| Claude (Claude Code) | not used here: the Claude runs of 8 Dec 2026 used fresh Claude helpers in a session (results/summary.md, Method); `claude -p` was not checked | — | not checked |

## Before trusting a run
- Check the app's data and training setting first (using-any-ai.md). The test set is invented, but the habit matters.
- Confirm the app really ran read-only: no file in the working copy changed (compare sha256 before and after).
- Note anything the app did beyond answering (opened other files, searched the web) in run.json.
