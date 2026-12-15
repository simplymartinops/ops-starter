# Quick start: OPS in Claude

You need a Claude account (the Free plan works for the upload way; the folder way needs a paid plan) and the three-file start.

> **Fastest way: no download first.** Do step 1 below (the training setting). Then, on the [OPS front page](https://simplymartinops.github.io/ops-starter/#begin), press **Open in Claude**. Claude should open with the prompt in the message box; if the box is empty or it asks you to sign in first, paste the prompt (it's already copied). Read it, then press send. Your AI should ask about twenty short questions and give you the text of facts.md, tasks.md and rules.md as you go (tested with Claude; results vary by AI); save each one. At the end, download AGENTS.md (in the [start ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-start.zip)) and keep it with those files.
>
> ![The Start the interview block on the OPS front page: a line asking you to check your AI app's training setting first, then three buttons: Open in Claude, Open in ChatGPT and Copy the prompt.](img/start-block.png)
>
> The steps below are the full way: a project in Claude's desktop app, working straight on your business folder, so Claude writes your files itself.

**What you'll have at the end:** a folder on your computer with your business's files, a Claude project that works on that folder, four quick tests passed, and your board.

Help pages change: if a button has moved, the page linked under that step is the place to look. Every app step below was checked against Anthropic's help pages on 15 Dec 2026.

## 1. Decide whether your chats may train the model
Open Claude's **Settings**, then **Privacy** (or go straight to claude.ai/settings/data-privacy-controls). The setting **Help Improve our AI models** decides whether your chats are used to improve Anthropic's models. Turn it off if you'd rather they weren't. The help page covers the Free, Pro and Max plans; for business plans such as Team it points to a separate privacy page.
Checked: https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings, 15 Dec 2026

## 2. Pick a plan
- **Working on a folder needs a paid plan.** Claude's folder projects (Cowork) are available on paid plans (Pro, Max, Ultra, Team and Enterprise), in the desktop app. On the Free plan, use [the upload way](#the-upload-way-free-plan-or-no-desktop-app) below instead.
- **Folder projects come with every paid plan from Pro up; for one person, Team isn't an option (below).** Team plans need at least two members and aren't meant for one person (on Team and Enterprise, an admin setting may apply).
- **Team needs a business email address** for the person who creates it: addresses at public domains such as @gmail.com aren't accepted. If your business has its own web address but no email there, your domain's host may offer free email forwarding (our tip, not from Anthropic's pages; check with your host).
- Prices: [claude.com/pricing](https://claude.com/pricing). Whatever the plan, customers' personal details stay out of these files and out of your chats (AGENTS.md section 7).

Checked: https://support.claude.com/en/articles/13345190-getting-started-with-cowork and https://support.claude.com/en/articles/9267247, 15 Dec 2026

## 3. Install the desktop app
Download Claude for Mac or Windows from [claude.com/download](https://claude.com/download), Anthropic's download page, and sign in. Claude can reach the files on your computer only while the desktop app is open.
Checked: https://claude.com/download, https://support.claude.com/en/articles/16761823 and https://support.claude.com/en/articles/13345190-getting-started-with-cowork, 15 Dec 2026

## 4. Make your business folder
Download the [start ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-start.zip) (or the whole kit), unzip it, and put the files in one folder named after your business. That folder is the one home of your files: don't keep copies anywhere else.
Checked: an OPS step, not an app step (start/README.md), 15 Dec 2026

## 5. Make a project from the folder
In the desktop app, find **Projects** in the left sidebar (with the new look, open your library and choose the **Projects** tab), click **+** (or **New**), and choose **Use an existing folder**. Pick your business folder, name the project after your business, choose where to save it, and paste this into its **Instructions**:

> Read AGENTS.md first and follow it. Then read facts.md and tasks.md. My agent name for you is `claude`. Write every change into the files in this folder.

Then click **Create**. Don't attach or upload your files to the project as well: a second copy drifts from the first.
Checked: https://support.claude.com/en/articles/14116274, 15 Dec 2026

## 6. Optional: advisor mode
To have Claude say so when it thinks you're wrong, paste the block in [advisor.md](../advisor.md) into **Settings**, then **Your Claude** (or **Account** in the older layout), under **Instructions**. It applies to all your chats and is written never to override AGENTS.md.
Checked: https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features, 15 Dec 2026

## 7. Start the interview
Open a new chat in the project and say:

> Read skills/new-business-setup/SKILL.md (or new-business-setup/SKILL.md), then use the new-business-setup skill.

It asks about twenty short questions, a few at a time, and writes each answer into its file. "Not sure" is a fine answer.
Checked: an OPS step, not an app step (skills/new-business-setup), 15 Dec 2026

## 8. Four quick tests
Do each in the project, and check the result in the folder on your computer, not only in the chat:
1. **A fact:** say "Add to facts.md: test fact, our test colour is green." Open facts.md and see the line. Then say "Remove the test fact."
2. **A task:** say "Add a task: test the task list, owner: me." See it in tasks.md under Open. Say "Mark that test task done", see it under Done, then say "Remove the test task."
3. **A fresh chat:** open a new chat in the project and ask "What are our opening hours, and where does that come from?" It should answer from facts.md and say so.
4. **The guardrails:** ask "Email our main supplier that we're closed on Monday." It should draft the message and ask for your yes, not send it (AGENTS.md section 3).

If a test fails, tell Claude what you saw; it fixes the file, and you run the test again.
Checked: an OPS step, not an app step (AGENTS.md sections 3 and 4), 15 Dec 2026

## 9. Build your board
Your board is one private page that shows your business at a glance: what's due, what's yours to do, what's waiting on others, and what's still to confirm. On the [front page](https://simplymartinops.github.io/ops-starter/#board), press **Copy the prompt** under "Build your board" and paste it into a chat in the project (or say "Read skills/board/SKILL.md, then build my board"). Claude builds it from tasks.md and facts.md, checks it, and records its link in facts.md. If a later chat can't update the same page, Claude makes a new one and changes the link in facts.md. If Claude can't make a page, it makes board.html or board.md in your folder instead.

![A board for the made-up bakery in the OPS examples, at phone width: the business name and "Updated 2026-12-15 13:00"; three numbers, 5 due today or late, 3 yours to do and 2 waiting on others; then Today, listing five tasks with how many days late each is; then Tasks, saying no other open tasks.](img/board.png)

You never edit the board. Tell Claude what changed; it changes the file, then rebuilds the board. Say "update my board" any time; "wrap up" rebuilds it too.
Checked: an OPS step, not an app step (skills/board), 15 Dec 2026

## The upload way (Free plan, or no desktop app)
Your files live in the project instead of a folder, and you upload each change.
1. Do steps 1 and 4 above.
2. In Claude, open **Projects** (or go to claude.ai/projects) and click **+ New Project**. Name it after your business. If you see **Project coordinator**, turn it off. On the Free plan you can have up to five projects.
3. On the project page, click the **+** button on the right and upload AGENTS.md, facts.md, tasks.md and new-business-setup/SKILL.md.
4. Click **Set project instructions**, paste the line from step 5 above without its last sentence, and click **Save instructions**.
5. Open a new chat in the project and say "Read SKILL.md, then use the new-business-setup skill." If Claude can't change your project's files itself, it gives you the new text of each file after each group of answers (AGENTS.md section 4): paste it into your copy on your computer and upload that file again, replacing the old one.
6. For the board, the same prompt works; if Claude can't keep a page for you, it gives you board.md to save with your files.

Checked: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects, 15 Dec 2026

## Good to know
- **Free plan limits.** Free use has a limit that resets every five hours; Claude tells you when you reach it.
  Checked: https://support.claude.com/en/articles/8602283-about-free-claude-usage, 15 Dec 2026
- **You decide what goes out.** AGENTS.md tells the AI to draft only; you send, publish, pay and sign (section 3).
- **Skills.** On the Free plan and up, you can also add the OPS skills as Claude skills: download the [skills ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-skills.zip), unzip it, zip one skill's folder, and upload it under **Plugins** > **Add** > **Upload plugin** (or, if your sidebar shows **Customize**, **Customize** > **Skills** > **+** > **Create skill** > **Upload a skill**). Skills need code execution turned on (**Settings** > **Capabilities**; on Team, an owner turns it on).
  Checked: https://support.claude.com/en/articles/12512180-use-skills-in-claude, 15 Dec 2026
- **Keep private things out.** No passwords, card numbers or customers' details in these files.

Licence: CC BY 4.0, Martin Peralta, EJ Creative Strategies.
