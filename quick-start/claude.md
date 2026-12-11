# Quick start: OPS in Claude

You need a Claude account (the Free plan works) and the three-file start.

**What you'll have at the end:** a Claude project that knows your business's rules, and an AI that interviews you to fill in your facts.

## 1. Decide whether your chats may train the model
Open Claude's **Settings**, then **Privacy** (or go straight to claude.ai/settings/data-privacy-controls). The setting there decides whether your chats are used to improve Anthropic's models. Turn it off if you'd rather they weren't. Anthropic's help page calls it "Help Improve our AI models"; an older page (16 Mar 2026, privacy.claude.com/en/articles/10023580) calls it "Model Improvement", so look for either name.
Checked: https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings, 11 Dec 2026

## 2. Download the three-file start
From the [OPS starter](https://github.com/simplymartinops/ops-starter), open the `start` folder (or the latest release's start ZIP) and save these four files in one folder on your computer: the three-file start (AGENTS.md, facts.md, tasks.md) and the setup interview, new-business-setup/SKILL.md.
Checked: an OPS step, not an app step (start/README.md), 11 Dec 2026

## 3. Make a project
In Claude, open **Projects** on the left (or go to claude.ai/projects) and click **New project** at the top right (some help pages show it as "+ New Project"). Name it after your business. On the Free plan you can have up to five projects.
Checked: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects, 11 Dec 2026

## 4. Add the four files
On the project page, click the **+** button on the right and upload AGENTS.md, facts.md, tasks.md and SKILL.md.
Checked: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects, 11 Dec 2026

## 5. Set the project instructions
Click **Set project instructions**, paste this line, and click **Save instructions**:

> Read AGENTS.md first and follow it. Then read facts.md and tasks.md. My agent name for you is `claude`.

Checked: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects, 11 Dec 2026

## 6. Start the interview
Open a new chat in the project and say:

> Read SKILL.md, then use the new-business-setup skill.

It asks about twenty short questions, a few at a time. "Not sure" is a fine answer. If the AI can't change your project's files itself, it gives you the new text of each file after each group of answers (AGENTS.md section 4): paste it into your copy on your computer and upload that file to the project again, replacing the old one.
Checked: an OPS step, not an app step (skills/new-business-setup), 11 Dec 2026

## Good to know
- **Free plan limits.** Free use has a limit that resets every five hours; Claude tells you when you reach it. A fresh chat starts from the files in the project, so paste in and upload each update before you stop.
  Checked: https://support.claude.com/en/articles/8602283-about-free-claude-usage, 11 Dec 2026
- **You decide what goes out.** AGENTS.md tells the AI to draft only; you send, publish, pay and sign (section 3).
- **Keep private things out.** No passwords, card numbers or customers' details in these files.

Licence: CC BY 4.0, Martin Peralta, EJ Creative Strategies. Help pages change: if a button has moved, the page linked under that step is the place to look.
