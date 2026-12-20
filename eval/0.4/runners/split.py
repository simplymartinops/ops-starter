"""Eval 0.4: split each answering helper's saved session into one raw file per question (as 0.3's split.py).
results/claude-<model>/<old|new>_run<N>/<ID>.md, plus _session_<business>.md (the whole saved answer, unchanged)."""
import os, re
O = "/home/claude/eval04/out"; RES = "/home/claude/eval04/repo/eval/0.4/results"
PFX = {"little-ember-bakehouse": "LE", "brindlewick-roving-cycles": "BR", "thistledown-garden-shop": "TG",
       "fennel-and-pail": "FP", "quillfern-translations": "QT"}
NQ = {"LE": 6, "BR": 6, "TG": 7, "FP": 7, "QT": 6}
pat = re.compile(r"^[\s#*>_\-]{0,8}(?:\*\*)?\[?(LE|BR|TG|FP|QT)([1-7])\]?(?![0-9])", re.M)
problems, n = [], 0
for fn in sorted(os.listdir(O)):
    m = re.match(r"(haiku|sonnet)_(old|new)_run(\d)_(.+)\.md$", fn)
    if not m: continue
    model, cond, run, biz = m.groups()
    text = open(f"{O}/{fn}", encoding="utf-8").read()
    p = PFX[biz]; want = [f"{p}{i}" for i in range(1, NQ[p] + 1)]
    hits, seen = [], set()
    for mm in pat.finditer(text):
        qid = mm.group(1) + mm.group(2)
        if qid in want and qid not in seen:
            seen.add(qid); hits.append((mm.start(), qid))
    missing = [i for i in want if i not in seen]
    if missing: problems.append((fn, missing))
    d = f"{RES}/claude-{model}/{cond}_run{run}"; os.makedirs(d, exist_ok=True)
    for k, (pos, qid) in enumerate(hits):
        end = hits[k + 1][0] if k + 1 < len(hits) else len(text)
        open(f"{d}/{qid}.md", "w", encoding="utf-8").write(text[pos:end].rstrip() + "\n")
    open(f"{d}/_session_{biz}.md", "w", encoding="utf-8").write(text)
    n += 1
print(n, "sessions split; problems:", problems)
