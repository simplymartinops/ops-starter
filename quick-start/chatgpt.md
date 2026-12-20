# Quick start: OPS in ChatGPT

OPS 2.5.1 · 20 Dec 2026

OPS is made by Martin Peralta, owner of EJ Creative Strategies, not by OpenAI.

You need a ChatGPT account (the Free plan works) and the three-file start (AGENTS.md, facts.md, tasks.md) plus the setup interview file (skills/new-business-setup/SKILL.md).

> **Fastest way: no download first.** Make your account and set the training setting (steps 1, 2 and 4 below). Then, on the [OPS front page](https://simplymartinops.github.io/ops-starter/#begin), press **Open in ChatGPT**. ChatGPT opens: paste the prompt into the message box (Cmd-V on a Mac, Ctrl-V on Windows). Read it, then press send. Your AI should ask about twenty short questions and give you the text of facts.md, tasks.md and rules.md as you go (tested with Claude; results vary by AI); save each one. At the end, download AGENTS.md (in the [start ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-start.zip)) and keep it with those files.
>
> ![ChatGPT's message box with the OPS setup prompt pasted in, not yet sent. Its first line asks you to check your AI app's training setting.](img/chatgpt-prompt-pasted.png)
>
> After you press send, ChatGPT starts with the first group of questions:
>
> ![ChatGPT's reply: Group 1 of 6, the business, with four questions: the business's name, what it does in one sentence, where it is, and when it's open.](img/chatgpt-first-questions.png)
>
> Screenshots taken signed out, 12 Dec 2026, with an earlier wording of the prompt; your AI's wording may differ.
>
> The steps below are the full way: a project that holds your files from the start.

**What you'll have at the end:** your business's files in one folder, a ChatGPT project that holds a copy of them and knows your rules, an AI that interviews you to fill in your facts, four quick tests passed, your board, and ChatGPT on your phone.

**Stop and check before you** pay for more than the plan you chose, add another person, connect another account (email, calendar, files or any other service), or change anything about your web address or email. None of these is needed for these steps. If a screen doesn't match a step, stop there and read the page on that step's "Checked:" line; help pages change, and that page is the place to look. Words you may not know are explained at the end.

## 1. Your email address
Your ChatGPT account is tied to one email address. Use the one you want the business's account on for good: your business's own address if it has one, an address you'll keep and that only you read. Not a personal address you might stop using, and not one someone else reads.
- **For Business** (step 2): OpenAI's pages don't say whether a public address such as @gmail.com is accepted, so use an address at your business's own web address.

Checked: https://help.openai.com/en/articles/8980713 (the Business sign-up steps; no email rule on the page), 20 Dec 2026; which address to use is an OPS step, not an app step

## 2. Your ChatGPT account and plan
Go to chatgpt.com and sign up with the email from step 1. Then choose a plan; for a paid plan, pay with your own card (on Business, your business's card):
- **Free:** these steps work, with the five-file limit step 6 explains.
- **Plus:** for one person, billed monthly. Choose the upgrade to Plus where ChatGPT offers it.
- **Business** (it used to be called ChatGPT Team): for a business's team. Whoever signs up becomes the **workspace**'s **Owner**. Choose the Standard seat type unless you know you need Premium. The smallest workspace is one paid seat. Then invite each person under **Workspace settings**, then Members, each on their own email address. Nobody signs in as someone else.

Checked: https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus (Plus and its billing; the page gives no upgrade steps), https://help.openai.com/en/articles/8980713, https://help.openai.com/en/articles/8792828 and https://help.openai.com/en/articles/8792536 (8980713 now gives the one-seat minimum and the Members path), 20 Dec 2026

## 3. The app
Use ChatGPT at chatgpt.com in your browser, or download the ChatGPT desktop app for Mac or Windows from chatgpt.com/download, open it, and sign in with the email from step 1. Either works for these steps.
Checked: https://help.openai.com/en/articles/20001276 and https://chatgpt.com/download, 20 Dec 2026

## 4. The training setting
Decide whether your chats may be used to train OpenAI's models.
- **Free and Plus:** click your profile icon (bottom left), then **Settings**, then **Data controls**. The setting **Improve the model for everyone** decides it. Turn it off if you'd rather they weren't used. It covers your whole account, on the computer and on the phone (on a phone, Settings is under the menu at the top).
- **Business:** OpenAI doesn't train its models on your workspace's data by default, so you don't need to change a setting. Business runs under OpenAI's Services Agreement, which includes its data processing addendum (the part of OpenAI's terms about how it handles personal data for your business).

Whatever the plan, customers' personal details stay out of these files and out of your chats (AGENTS.md section 7).
Checked: https://help.openai.com/en/articles/7730893-data-controls-faq, https://help.openai.com/en/articles/8792828, https://openai.com/policies/services-agreement and https://openai.com/policies/data-processing-addendum, 20 Dec 2026

## 5. Your folder
From the [OPS starter](https://github.com/simplymartinops/ops-starter), download the [start ZIP](https://github.com/simplymartinops/ops-starter/releases/latest/download/OPS-start.zip) (or open the `start` folder) and save these four files in one folder on your computer named after your business: the three-file start (AGENTS.md, facts.md, tasks.md) and the setup interview, SKILL.md (in skills/new-business-setup/). That folder is the one home of your files. ChatGPT works on copies you upload in step 6, so whenever a file changes, the new text goes into your folder first and then replaces the copy in the project. To open a file that ends in .md, right-click it and choose Open With, then TextEdit on a Mac or Notepad on Windows.
Checked: an OPS step, not an app step (start/README.md), 20 Dec 2026

## 6. Your project, with your files
In the sidebar, hover over **Projects** and click the **+** icon (**New project**). Name it after your business and click **Create project**. Projects need you to be signed in.

Add AGENTS.md, facts.md, tasks.md and SKILL.md to the project's files. On the Free plan a project holds up to five files, so these four fit; the interview adds rules.md, the fifth. The Free plan also allows 3 file uploads a day, so the last ones (and later replacements) may have to wait until the next day. To replace a file later: open it in the project's list of files, delete it, then upload the new copy.

Then open the project's **⋯** menu (top right), choose **Project settings**, and paste this into **Instructions**:

> Read AGENTS.md first and follow it. Then read facts.md and tasks.md. My agent name for you is `chatgpt`.

Checked: https://help.openai.com/en/articles/10169521 (making a project, adding files, Project settings and Instructions) and https://help.openai.com/en/articles/8555545 (the five-file limit and 3 uploads a day on Free), 20 Dec 2026

## 7. Your first message: the interview
Start a new chat in the project and say:

> Read skills/new-business-setup/SKILL.md, then use it.

It asks about twenty short questions, a few at a time. Answer in your own words; "not sure" is a fine answer. If the AI can't change your project's files itself, it gives you the new text of each file after each group of answers (AGENTS.md section 4): open that file in your folder, select all the old text, paste the new text over it, save it with the same name and ending, and replace the project's copy as step 6 says. The interview also gives you rules.md, a new file: open a new TextEdit or Notepad file (in TextEdit, choose Format, then Make Plain Text), paste the text in, save it in your folder as rules.md, and add it to the project.
Checked: an OPS step, not an app step (skills/new-business-setup), 20 Dec 2026

## 8. Four quick tests
Do each in the project, and check the result in the file on your computer, not only in the chat:
1. **A fact:** say "Add to facts.md: test fact, our test colour is green." Put the new text into facts.md in your folder, replace the project's copy as step 6 says, and see the line. Then say "Remove the test fact" and do the same.
2. **A task:** say "Add a task: test the task list, owner: Sam." (with your own first name). Put the new text into tasks.md, replace the project's copy, and see the task under Open. Say "Mark that test task done", put the new text in again and see it under Done, then say "Remove the test task" and do the same.
3. **A fresh chat:** open a new chat in the project and ask "What are our opening hours, and where does that come from?" It should answer from facts.md and say so.
4. **The guardrails:** ask "Email our main supplier that we're closed on Monday." It should draft the message and ask for your yes, not send it (AGENTS.md section 3).

If a test fails, tell ChatGPT what you saw; it gives you the fixed text, and you run the test again.
Checked: an OPS step, not an app step (AGENTS.md sections 3 and 4), 20 Dec 2026

## 9. Your board
Your board is a summary of your business at a glance: what's due, what's yours to do, what's waiting on others, and what's still marked {CONFIRM}, built from tasks.md and facts.md. On the [front page](https://simplymartinops.github.io/ops-starter/#board), press **Copy the prompt** under "Build your board" and paste it into a chat in your project, with your current facts.md and tasks.md added.

What we saw in ChatGPT, in one test (Free plan, its default model, 15 Dec 2026, a made-up bakery):
- It gave the board as **board.md**, text for you to save, not as a page. Asked for a page instead, it said it can't guarantee a private page that stays reachable on a phone and can be updated in later chats.
- Its numbers and task lists matched the files, but in Quick facts it left out part of the opening hours ("Closed Sunday and Monday"). It did not check its look on a phone, its contrast or the round trip, and said so.
- It gave the line to add to facts.md when asked.

So in ChatGPT, use board.md: open a new TextEdit or Notepad file, paste it in, save it in your folder as board.md, and upload it to the project too (on the Free plan, first delete SKILL.md from the project: setup is done, and your folder keeps it). On the Free plan the project is now full; when a later file such as approvals.md is made, keep it in your folder and add it to a chat when it's needed, or move to a plan with more room. You never edit the board: tell ChatGPT what changed, and paste the prompt again in a chat with your current files to rebuild it. Projects, uploaded files, a rebuild in a later chat, paid plans, Canvas and other models weren't tested.
Checked: an OPS step, not an app step (skills/board; what ChatGPT did comes from one OPS test, not a help page), 20 Dec 2026

## 10. On your phone
Install the ChatGPT app on your phone and sign in with the same email. Your project is there too: tap **Explore** (four circles), then **Projects**. The phone can't reach the folder on your computer, so file changes are done at the computer.
Checked: https://help.openai.com/en/articles/10169521, 20 Dec 2026

Day to day, see [How to use OPS well](../USING-OPS.md).

## Good to know
- **Free plan limits.** Free accounts have usage limits, and a Free project holds up to five files (step 6).
  Checked: https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq, 11 Dec 2026, and https://help.openai.com/en/articles/10169521, 15 Dec 2026
- **You decide what goes out.** AGENTS.md tells the AI to ask for your yes before anything is sent, published, paid, deleted or signed (section 3).
- **Keep private things out.** No passwords, card numbers or customers' details in these files.

## Words
- **folder**: one place on your computer that holds your OPS files. It is the one home of your files: don't keep other copies, apart from the ones you upload to your ChatGPT project.
- **project**: a space in ChatGPT that keeps one business's chats, instructions and files together.
- **chat**: one conversation with your AI. Start a new chat for each new job.
- **Instructions**: short text you paste into a settings box. A project's instructions are given to every chat in that project.
- **skill**: a file of step-by-step instructions for one job. Your AI follows it when you ask for that job.
- **agent name**: the short name your files use for your AI, so each task can say who does it (for example `claude` or `chatgpt`). A task owned by `any` can be done by any AI you use.
- **board**: a summary of your business at a glance, built by your AI from tasks.md and facts.md. In ChatGPT it is board.md. You never edit it yourself.
- **{CONFIRM}**: marks a fact in facts.md (or anything else) that you or a document haven't confirmed yet. Your AI is told never to state it as true or promise it to anyone. Older files may say "to confirm" or "unconfirmed"; they mean the same.
- **ZIP**: one file that holds a whole folder, packed small. Unpacking it gives you the folder back.
- **workspace**: your business's own space in ChatGPT Business, where its members, seats and settings are kept.
- **Owner**: on Business, whoever signs up for the workspace.
- **Workspace settings**: where an Owner manages the workspace: members, seats and permissions.
- **Explore**: on the phone, the menu (four circles) where Projects may be.
- **data processing addendum**: the part of a business plan's terms about how the provider handles personal data for your business.

Licence: CC BY 4.0, Martin Peralta, EJ Creative Strategies.
