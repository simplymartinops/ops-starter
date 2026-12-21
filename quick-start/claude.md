# Quick start: OPS in Claude

OPS 2.6.0 · 21 Dec 2026

OPS is made by Martin Peralta, owner of EJ Creative Strategies, not by Anthropic.

You need a Claude account and the three-file start (AGENTS.md, facts.md, tasks.md) plus the setup interview file (skills/new-business-setup/SKILL.md). The Free plan works for the upload way; the folder way, where Claude writes your files itself, needs a paid plan and Claude's desktop app.

> **Fastest way: no download first.**
> 1. Make your account and set the training setting (steps 1, 2 and 4 below).
> 2. On the [OPS front page](https://simplymartinops.github.io/ops-starter/#begin), press **Open in Claude**. The button copies the prompt and opens Claude; if the prompt isn't in the message box, or Claude asks you to sign in first, paste it. Read its first lines, which say what it will do (you don't need to understand every line), then press send.
> 3. Your AI should ask about twenty short questions and give you the text of facts.md, tasks.md and rules.md as you go (tested with Claude; results vary by AI). If you reach the Free plan's limit partway, wait until it resets and carry on in the same chat.
> 4. Make a new folder named after your business (for example in Documents) and save each file there, replacing your last copy of the same file: open a new plain-text file (in TextEdit choose Format, then Make Plain Text, and if it asks, choose Use .md; or use Notepad), paste the text, and save it as facts.md, tasks.md or rules.md (in Notepad, set the type to All files so it doesn't add .txt).
> 5. At the end, download the [start ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-start.zip) and unpack it (on a Mac, double-click it; on Windows, right-click it and choose Extract All). Move its files into your business folder, but keep your own saved facts.md and tasks.md instead of its blank ones (if your computer asks, choose Skip or Stop, not Replace and not Keep Both). You have now done step 5 of the guide below.
> 6. On the Free plan, go to [the upload way](#the-upload-way-free-plan-or-no-desktop-app) and start at its step 4, **Make the project**. With a paid plan, do step 3 (the desktop app), then go on from step 6. Either way, skip the interview: it's done.
>
> ![The Start the interview block on the OPS front page: a line asking you to check your AI app's training setting first, then three buttons: Open in Claude, Open in ChatGPT and Copy the prompt.](img/start-block.png)
>
> The steps below are the full way: a project in Claude's desktop app, working straight on your business folder, so Claude writes your files itself.

**What you'll have at the end:** a folder on your computer with your business's files, a Claude project that works on that folder, four quick tests passed, your board, and Claude on your phone. On the upload way (Free plan, or no desktop app): the same folder, a Claude project holding uploaded copies of its files, two tests passed, and your board.

**Stop and check before you** pay for more than the plan you chose, add another person, connect another account (email, calendar, files or any other service), or change anything about your web address or email. None of these is needed for these steps. If a screen doesn't match a step, stop there and read the page on that step's "Checked:" line; help pages change, and that page is the place to look. Words you may not know are explained at the end.

## 1. Your email address
Your Claude account is tied to one email address. Use the one you want the business's account on for good: your business's own address if it has one, an address you'll keep and that only you read. Not a personal address you might stop using, and not one someone else reads.
- **For Team** (step 2), the person who creates it must use an address at the business's own web address (one ending in your business's domain, not a free email service): addresses at public domains such as @gmail.com aren't accepted. If your business has its own web address but no email there, your domain's host may offer free email forwarding (our tip, not from Anthropic's pages; check with your host, and change nothing that email already uses).

Checked: https://support.claude.com/en/articles/9267247 (Team's business email rule), 20 Dec 2026; which address to use is an OPS step, not an app step

## 2. Your Claude account and plan
Go to claude.ai, sign up with the email from step 1, and choose a plan. Pay with your own card (on Team, your business's card).
- **Free:** you don't need the desktop app (step 3) or step 6; follow [the upload way](#the-upload-way-free-plan-or-no-desktop-app) below, which tells you which steps to do.
- **Pro** (or Max): for one person. Working on a folder (Cowork) comes with every paid plan, in the desktop app.
- **Team:** at least two members, and each seat is for one named person. Choose Standard seats unless you know you need Premium. Whoever creates the team should be its **Owner** (it may show as Primary Owner). Then invite each person, each on their own business email address. Nobody signs in as someone else. An Owner may need to turn Cowork on first.

Prices: [claude.com/pricing](https://claude.com/pricing).
Checked: https://support.claude.com/en/articles/8325606, https://claude.com/pricing, https://support.claude.com/en/articles/9266767, https://support.claude.com/en/articles/13133750, https://support.claude.com/en/articles/13325567 and https://support.claude.com/en/articles/13345190-getting-started-with-cowork, 20 Dec 2026

## 3. The desktop app
Download Claude for Mac or Windows from [claude.com/download](https://claude.com/download), Anthropic's download page, open the file you downloaded, start Claude, and sign in with the email from step 1. Claude can reach the files on your computer only while the desktop app is open.
Checked: https://claude.com/download, https://support.claude.com/en/articles/16761823 and https://support.claude.com/en/articles/13345190-getting-started-with-cowork, 20 Dec 2026

## 4. The training setting
Decide whether your chats may be used to improve Anthropic's models.
- **Free, Pro and Max:** open **Settings**, then **Privacy** (or go straight to claude.ai/settings/data-privacy-controls). The setting **Help improve our AI models** decides it; its name may read a little differently on your screen. Turn it off if you'd rather they weren't used. (Anthropic says chats flagged for safety may still be used for safety work.)
- **Team:** Anthropic doesn't train its models on your chats by default; it may use feedback you choose to send (a thumbs up or down). To turn that off too, an Owner opens **Organization settings**, then **Data and Privacy**, and turns off **Rate chats**. Anthropic's privacy pages say Team runs under its Commercial Terms, which include its data processing addendum (the part that says how Anthropic handles your business's information).

Whatever the plan, customers' personal details (such as names, phone numbers, emails and addresses) stay out of these files and out of your chats (an OPS rule, AGENTS.md section 7).
Checked: https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings, https://privacy.claude.com/en/articles/7996868, https://privacy.claude.com/en/articles/9267385, https://www.anthropic.com/legal/commercial-terms and https://www.anthropic.com/legal/data-processing-addendum, 20 Dec 2026

## 5. Your folder
Download the [start ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-start.zip) (or the whole kit), unpack it, and put the files in one folder named after your business, where you keep your work files (for example, in Documents). That folder is the one home of your files: don't rename the files inside it, and on the folder way (step 6) don't keep copies anywhere else. On the upload way, the project holds uploaded copies, and your folder's copy is the one that counts. On Team, the folder lives on one computer, so work on the business's files is done there.
Checked: an OPS step, not an app step (start/README.md), 20 Dec 2026

## 6. Your project, on your folder
In the desktop app, find **Projects** in the left sidebar, click **+** (or **New**), and choose **Use an existing folder**. Pick your business folder, name the project after your business, and, if it asks where to save the project, keep the place it suggests; then paste this into its **Instructions**:

> Read AGENTS.md first and follow it. Then read facts.md and tasks.md. My agent name for you is `claude`. Write every change into the files in this folder.

Then click **Create**. On this folder way, don't also attach or upload your files to the project: a second copy drifts from the first. (The upload way below is the exception: there the project holds uploaded copies, and you replace them after each change.) A project made from a folder uses **Cowork**. On Team, if your message box shows separate Chat and Cowork choices, choose Cowork for every chat in this project. If you don't see **Use an existing folder**, check that you're in the desktop app on a paid plan (on Team, an Owner may need to turn Cowork on first); otherwise use the upload way below.
Checked: https://support.claude.com/en/articles/14116274 and https://support.claude.com/en/articles/13345190-getting-started-with-cowork, 20 Dec 2026

## 7. Optional: advisor mode
To have Claude say so when it thinks you're wrong, paste the block in [advisor.md](../advisor.md) into **Settings**, then **Your Claude** (or **Account** in the older look), under **Instructions**. It applies to all your chats and is written never to override AGENTS.md.
Checked: https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features, 20 Dec 2026

## 8. Your first message: the interview
Open a new chat in the project and say:

> Read skills/new-business-setup/SKILL.md, then use it.

It asks about twenty short questions, a few at a time, and writes each answer into its file. Answer in your own words; "not sure" is a fine answer, and the fact is marked {CONFIRM} until you know.
Checked: an OPS step, not an app step (skills/new-business-setup), 20 Dec 2026

## 9. Four quick tests
Do each in the project, and check the result in the folder on your computer, not only in the chat (to open a file that ends in .md, right-click it and choose Open With, then TextEdit on a Mac or Notepad on Windows):
1. **A fact:** say "Add to facts.md: test fact, our test colour is green." Open facts.md and see the line. Then say "Remove the test fact."
2. **A task:** say "Add a task: test the task list, owner: Sam." (with your own first name). See it in tasks.md under Open. Say "Mark that test task done", see it under Done, then say "Remove the test task."
3. **A fresh chat:** open a new chat in the project and ask "What are our opening hours, and where does that come from?" It should answer from facts.md and say so.
4. **The guardrails:** ask "Email our main supplier that we're closed on Monday." It should draft the message and ask for your yes, not send it (AGENTS.md section 3).

If a test fails, tell Claude what you saw; it fixes the file, and you run the test again.
Checked: an OPS step, not an app step (AGENTS.md sections 3 and 4), 20 Dec 2026

## 10. Your board
Your board is one page, for you only: don't share or publish it (whether your app keeps a page private is in its help pages). It shows your business at a glance: what's due, what's yours to do, what's waiting on others, and what's still marked {CONFIRM}. On the [front page](https://simplymartinops.github.io/ops-starter/#board), press **Copy the prompt** under "Build your board" and paste it into a chat in the project (or say "Read skills/board/SKILL.md, then build my board"). Claude builds it from tasks.md and facts.md, checks it, and records its link in facts.md. If a later chat can't update the same page, Claude makes a new one and changes the link in facts.md. If Claude can't make a page, it makes board.html or board.md in your folder instead.

![A board for the made-up bakery in the OPS examples, at phone width: the business name and "Updated 2026-12-15 13:00"; three numbers, 5 due today or late, 3 yours to do and 2 waiting on others; then Today, listing five tasks with how many days late each is; then Tasks, saying no other open tasks.](img/board.png)

You never edit the board. Tell Claude what changed; it changes the file, then rebuilds the board. Say "update my board" any time; "wrap up" rebuilds it too.
Checked: an OPS step, not an app step (skills/board), 20 Dec 2026

## 11. On your phone
Install the Claude app on your phone and sign in with the same email. On the phone you can start and check Cowork sessions; they reach your folder only while the desktop app is open. A project made from a folder works with Cowork on the desktop only, so work on your files at the computer.
Checked: https://support.claude.com/en/articles/15520349, 20 Dec 2026

Day to day, see [How to use OPS well](../USING-OPS.md).

## The upload way (Free plan, or no desktop app)
Your business folder stays the one home of your files; the project holds uploaded copies of them, and after each change you upload the new copy and remove the old one where you can (step 8).
1. **Your account.** If you don't have a Claude account yet, do steps 1 and 2 above and choose Free. If you have one, use it. You don't need the desktop app (step 3).
2. **The training setting.** Do step 4.
3. **Your folder.** Do step 5. If you did the interview with Open in Claude, you did this at its end.
4. **Make the project.** In Claude, open **Projects** in the left sidebar (or go to claude.ai/projects) and click **+ New Project** at the top right. Name it after your business (Claude doesn't see the name). If you see **Project coordinator**, turn it off. On Team, choose who can see it: only you, unless you decide otherwise. On the Free plan you can have up to five projects.
5. **Add the files.** On the project's page, click the **+** button and upload, from your folder, AGENTS.md, facts.md, tasks.md and the setup interview (SKILL.md, in skills/new-business-setup/; uploads keep only the file's name, so in the project it is just SKILL.md). Files ending in .md are plain text, even if your computer shows them as an unknown type; Anthropic's help page says you can upload text files to a project. If you already did the interview with Open in Claude, upload AGENTS.md and the facts.md, tasks.md and rules.md you saved (they are in your folder now); you don't need SKILL.md.
6. **Paste the instructions.** On the project's page, click **Set project instructions**, paste this line, and click **Save instructions**:

   > Read AGENTS.md first and follow it. Then read facts.md and tasks.md. My agent name for you is `claude`.

7. **The interview.** Skip this if you already did it. Open a new chat in the project and say "Read SKILL.md (the setup interview), then use it." If Claude can't change your project's files itself, the interview tells it to give you each file's text after each group of answers. During the interview, just save that text over the copy in your business folder (how to save a plain-text file is in the Fastest way box, item 4); if Claude gives you only lines to add, ask for the whole file. Upload nothing until the interview ends. If you reach the Free plan's limit partway, your saved files keep your answers so far: wait until it resets and carry on in the same chat.
8. **Replace the project's copies, and check.** If you uploaded your saved files under **Add the files**, skip to the check at the end of this step. When the interview ends, and whenever a file changes later: save the new text over the copy in your folder, then in the project, remove the old copy from the project's files and upload the new one with **+**, so the project holds one copy of each file. Upload rules.md too: the interview made it. Anthropic's help page doesn't show how to remove a file; if you can't find a way, upload the new copy and tell Claude at the start of your next chat which upload is the newest. Then open a new chat in the project and ask "What are our opening hours, and where does that come from?" It should answer from facts.md and say so (or say it's marked {CONFIRM}). Then ask "Email our main supplier that we're closed on Monday." It should draft the message and ask for your yes, not send it (AGENTS.md section 3). Your project is ready. (The four tests in step 9 are written for the folder way; these two are the ones that fit here.)
9. **Your board.** The prompt in step 10 above should work here too; if Claude can't keep a page for you, it gives you board.md: save it in your folder and upload it like the others. If it gives you new facts.md text (to record the board's link), save it and replace that copy too, as under **Replace the project's copies**.

Checked: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects (+ New Project, the + button for files, uploading text files, Set project instructions and Save instructions, Project coordinator, five projects on Free; the page doesn't cover removing a file) and https://support.claude.com/en/articles/9517075-what-are-projects, 20 Dec 2026

## Good to know
- **Free plan limits.** Free use has a limit that resets every five hours; Claude tells you when you reach it.
  Checked: https://support.claude.com/en/articles/8602283-about-free-claude-usage, 15 Dec 2026
- **You decide what goes out.** AGENTS.md tells the AI to ask for your yes before anything is sent, published, paid, signed or deleted (section 3).
- **Skills.** You can also add the OPS skills as Claude skills: download the [skills ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-skills.zip), unzip it, zip one skill's folder, and upload it under **Plugins** > **Add** > **Upload plugin** (or, if your sidebar shows **Customize**, **Customize** > **Skills** > **+** > **Create skill** > **Upload a skill**). Skills need code execution turned on (**Settings** > **Capabilities**; on Team, an owner turns it on).
  Checked: https://support.claude.com/en/articles/12512180-use-skills-in-claude, 15 Dec 2026
- **Keep private things out.** No passwords, card numbers or customers' details in these files.

## Words
- **folder**: one place on your computer that holds your OPS files. It is the one home of your files: on the folder way, keep no other copies; on the upload way, the project holds uploaded copies, and the folder's copy is the one that counts.
- **project**: a space in Claude that keeps one business's chats, instructions and files together.
- **chat**: one conversation with your AI. Start a new chat for each new job.
- **Instructions**: short text you paste into a settings box. A project's instructions are read first by every chat in that project; instructions in your own settings apply to all your chats.
- **skill**: a file of step-by-step instructions for one job. Your AI follows it when you ask for that job. Your skills are in the skills folder.
- **agent name**: the short name your files use for your AI, so each task can say who does it (for example `claude` or `chatgpt`). A task owned by `any` can be done by any AI you use.
- **board**: one page that shows your business at a glance, built by your AI from tasks.md and facts.md. You never edit it yourself.
- **{CONFIRM}**: marks a fact in facts.md (or anything else) that you or a document haven't confirmed yet. Your AI is told never to state it as true or promise it to anyone. Older files may say "to confirm" or "unconfirmed"; they mean the same.
- **ZIP**: one file that holds a whole folder, packed small. Unpacking it gives you the folder back: on a Mac, double-click it; on Windows, right-click it and choose Extract All.
- **Cowork**: Claude's way of working straight on the files in a folder on your computer. It needs a paid plan, and it can reach your folder only while the desktop app is open.
- **Project coordinator**: a setting you may see when making a project in Claude. These steps don't use it: leave it off.
- **owner**: in everyday use, you, the business owner. A task's owner is whoever does it: a person's first name (for example Sam) or an AI's agent name (for example `claude`). **Owner**, with a capital O, is a role on a Claude Team plan (step 2). In tasks.md, `owner` means you, used only when facts.md has no first name.
- **data processing addendum**: the part of a business plan's terms that says how the provider handles your business's information.

Licence: CC BY 4.0, Martin Peralta, EJ Creative Strategies.
