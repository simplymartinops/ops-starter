# Using any AI with this folder

OPS core is plain text, so any AI that can read files can work from it. There are three ways to give it the folder, from best to simplest. Pick the first one your AI offers.

## 1. The AI can open the folder itself
Some AI apps and coding tools can be pointed at a folder on your computer and read and write the files in it. Many of them read AGENTS.md on their own (the AGENTS.md format lists the tools that do: agents.md).
- Give it this folder, or only one business's folder inside examples/ or your own.
- Tell it its agent name, the name tasks.md uses for it (for example `chatgpt`, `grok`, `gemini`, `local`), so it takes only its own tasks.
- Start with: "Read AGENTS.md and the business's AGENTS.md, then tasks.md. Take the tasks owned by <your agent name> or `any`."

## 2. The AI can keep files in a project
Many chat apps let you make a project (or a custom assistant) with uploaded files and its own instructions.
- Paste AGENTS.md into the project's instructions.
- Upload the business's files: its AGENTS.md, facts.md, tasks.md, rules.md, lessons.md, approvals.md, checklist.md, and any skill from skills/ you want it to use.
- It usually can't change the uploaded files. It gives you the lines to paste, and you paste them in and upload the changed file again.

## 3. A plain chat
- Paste AGENTS.md as your first message, then paste or attach the files the task needs.
- Paste back any changed lines it gives you into your files.

## Whichever way you use
- **Check what it may learn from.** Some apps, often on free plans, may use what you give them to train their models unless you turn that off. Look for the training or data setting before you give it anything, and keep anything you wouldn't publish out of the folder.
- **Don't give it secrets.** No passwords, card numbers, customers' personal details, or keys and codes to anyone's home or account. They don't belong in these files at all.
- **Small local models** (running on your own computer) can do routine work but make more mistakes with rules: check their answers more closely, never let one be the only reader of anything a customer relies on, keep customers' records away from it, and keep sending, publishing and spending with you. eval/README.md shows how to test one on your own files.
- **Downloading a model.** Take it only from the official registry and the publisher named on the model's own page; check its size against the listing, and its checksum where one is published. Check a package's name the same way before installing it: look-alike names are used to spread malware.
- **What it costs.** AI apps limit or charge by how much text the AI reads and writes, and in a long chat it carries everything said so far into each new step. So give each chat one task, start a big job in a fresh chat, and keep the instructions loaded into every chat short. In the author's own measurements with Claude's usage report (Nov to Dec 2026), each chat started at about 82,000 to 85,000 weighted tokens before any work, and a step late in a long chat cost about half again as much as one early on (about 69,000 against 46,000). Other apps measure differently; read your own app's usage report.
- **Several AIs at once:** they meet in tasks.md and handoff/ (AGENTS.md, section 4). Give each a different agent name.
- **Only you give the yes.** Whatever the AI, sending, publishing, spending and deleting wait for your own message.

## App by app
These steps differ by app and change often. Each is checked on the app itself before it is written here.

| App | How to give it the folder | Training setting | Checked |
|---|---|---|---|
| ChatGPT | The ChatGPT desktop app, from chatgpt.com/codex: open Codex and choose the folder as the project; it reads AGENTS.md itself. Before that, set a permission profile in `~/.codex/config.toml` that denies everything outside the opened folder, make it the default (`default_permissions`), and test it by asking it to read a file outside. To run it without a window, the Codex command line (`codex exec`), under the same profile; if `codex exec` won't start, allow it to read its own program folders (~/.local/bin, ~/.codex/packages). | Settings → Data controls → "Improve the model for everyone" off. OpenAI's help page says this setting covers Codex too. | 8 Dec 2026 |
| Grok | Grok Build (`grok`) starts in a folder, but in one check on 8 Dec 2026 (Grok Build 2.0.15, started with `--sandbox strict`) it read a file outside that folder without asking. We don't recommend giving it a folder on your own computer. | grok.com → Settings → Data controls → "Improve the Model" off; if you sign in with X, also X → Privacy and safety → Grok & Third-party Collaborators off. | 8 Dec 2026 |
| Gemini | Google's Antigravity CLI (`agy`, from antigravity.google); since 18 June 2026 the older Gemini CLI no longer works with personal Google accounts. Start it in the folder (`cd <folder> && agy`); it reads AGENTS.md itself. Its default mode can read files outside the folder, so first add deny rules in `~/.gemini/antigravity-cli/settings.json` for what it must not see, both for reading files (`read_file(<path>)`) and for shell commands (`command(...)`), and test both. Free use has a weekly limit. | Google's Antigravity terms say your interactions are used to improve Google's products unless you change the setting. Google's developer forum (not an official page) names these: untick the data-sharing box on first launch, then `/config` → "Enable Telemetry" off. | 8 Dec 2026 |
| Claude | The Claude desktop app: add the folder to a conversation or project in the app, or start Claude Code in the folder. This folder's CLAUDE.md tells it to read AGENTS.md first. | Free, Pro and Max: Settings → Privacy, the choice to help improve Claude. Team and Enterprise plans aren't used for training. | 8 Dec 2026 |
| A local model | Through Ollama on your computer. It can't open a folder itself: eval/runners/run_local.py pastes the files into the prompt (way 3 above, done by a script). | Runs on your computer, so there is no maker's training setting. | 8 Dec 2026 |
