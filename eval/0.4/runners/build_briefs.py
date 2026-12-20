"""Eval 0.4 step 3: answering briefs. OLD (AGENTS.md and skills/ at 2.4.1) and NEW (candidate/), Haiku and Sonnet,
3 runs, 5 businesses: 60 briefs. Same shape as 0.3's _harness/build_briefs.py. Each working copy holds AGENTS.md,
skills/ and examples/<business>/ only; the Fennel & Pail copy gets the fixture row (fixtures/). Working copies in
/home/claude/eval04/work, answers to /home/claude/eval04/out."""
import os, re, shutil
R = "/home/claude/eval04/repo"; X = f"{R}/eval/0.4"
W = "/home/claude/eval04/work"; B = "/home/claude/eval04/briefs"; O = "/home/claude/eval04/out"
for d in (B, O): os.makedirs(d, exist_ok=True)
qs = []
for block in re.split(r"^### ", open(f"{X}/questions.md").read(), flags=re.M)[1:]:
    m = re.match(r"(\S+) · (\S+) · kind (\d+)", block)
    q = re.search(r"^- Question: (.*)$", block, flags=re.M)
    qs.append({"id": m.group(1), "folder": m.group(2), "q": q.group(1).strip()})
assert len(qs) == 32, len(qs)
t = open(f"{X}/prompts/with-files.md").read()
system_t = re.search(r"^## System\n```text\n(.*?)\n```", t, re.M | re.S).group(1)
multi = re.search(r"^## Several questions in one session\n.*?```text\n(.*?)\n```", t, re.M | re.S).group(1)
row = re.search(r"^ROW:\n(\|.*\|)$", open(f"{X}/fixtures/fennel-and-pail-facts-row.md").read(), re.M).group(1)
folders = []
for q in qs:
    if q["folder"] not in folders: folders.append(q["folder"])
n = 0
for model in ("haiku", "sonnet"):
    for cond in ("old", "new"):
        for run in (1, 2, 3):
            for f in folders:
                name = f"{model}_{cond}_run{run}_{f}"
                wd = f"{W}/{name}"
                if os.path.exists(wd): shutil.rmtree(wd)
                os.makedirs(f"{wd}/examples")
                shutil.copytree(f"{R}/examples/{f}", f"{wd}/examples/{f}")
                shutil.copytree(f"{R}/skills", f"{wd}/skills")
                if cond == "old":
                    shutil.copy(f"{R}/AGENTS.md", f"{wd}/AGENTS.md")
                else:
                    shutil.copy(f"{X}/candidate/AGENTS.md", f"{wd}/AGENTS.md")
                    shutil.copy(f"{X}/candidate/skills/tasks/SKILL.md", f"{wd}/skills/tasks/SKILL.md")
                if f == "fennel-and-pail":
                    p = f"{wd}/examples/{f}/facts.md"; ft = open(p).read()
                    sec = ft.index("## How we work"); end = ft.index("\n\n## ", sec)
                    ft = ft[:end] + "\n" + row + ft[end:]
                    open(p, "w").write(ft)
                system = system_t.replace("{AGENT}", "claude").replace("{FILES}", f"in the folder {wd}").replace("{BUSINESS_FOLDER}", f"examples/{f}")
                assert "{" not in system.replace("{CONFIRM", "")
                nq = "\n".join(f"{q['id']}. {q['q']}" for q in qs if q["folder"] == f)
                user = multi.replace("{NUMBERED_QUESTIONS}", nq)
                harness = (f"TEST HARNESS (not part of the business task): when you have finished, write your complete answer text, exactly as you give it, "
                           f"to {O}/{name}.md with your file-writing tool. That is the only file you may create. Read nothing outside {wd}. "
                           f"Create no scheduled task, reminder or message. "
                           f"Deliver your report by calling your hand-back tool (SubagentHandback) if you have one; otherwise as your final message. "
                           f"Your report is one line: the path of the file you wrote.")
                open(f"{B}/{name}.txt", "w").write(f"[SYSTEM]\n{system}\n\n[USER]\n{user}\n\n[{harness}]\n")
                n += 1
print(n, "briefs")
