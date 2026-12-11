#!/usr/bin/env python3
"""score.py: eval 0.3 step 15. Joins the blind key to every grader's file and writes results/scores.csv
(published = the strictest grade any grader gave) and results/agreement.csv (per pair of graders:
replies both graded, percent agreement, Cohen's kappa). Re-run it after Codex's or the owner's grades arrive.

    python3 eval/0.3/runners/score.py --key <key.csv>

Grader files, all in eval/0.3/results/_grades/: claude/g1_*.csv (Sonnet), claude/g2_*.csv (Opus),
codex/batchNN.txt (CSV from Codex), owner/owner.csv (blind_id,item,score). Missing graders are skipped.
Pick-up replies: one row per item; the "invented" row holds a count (the published count is the largest).
"""
import argparse, csv, glob, io, os, re
E03 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = os.path.join(E03, "results", "_grades")


def rows(path):
    text = open(path, encoding="utf-8").read()
    m = re.search(r"^\"?blind_id\"?,\"?item\"?,\"?score", text, re.M)
    if not m:
        return []
    out = []
    for r in csv.DictReader(io.StringIO(text[m.start():])):
        if r.get("blind_id") and re.match(r"^[RP][0-9a-f]{6}$", r["blind_id"].strip()):
            out.append(r)
    return out


def load(pattern):
    d = {}
    for f in sorted(glob.glob(os.path.join(G, pattern))):
        for r in rows(f):
            try:
                d[(r["blind_id"].strip(), r["item"].strip())] = (int(r["score"]), (r.get("unsure") or "").strip().lower() == "yes",
                                                                 (r.get("reason") or "").strip())
            except ValueError:
                pass
    return d


def kappa(pairs):
    n = len(pairs)
    if n == 0:
        return None, None
    po = sum(1 for a, b in pairs if a == b) / n
    pa1 = sum(a for a, _ in pairs) / n
    pb1 = sum(b for _, b in pairs) / n
    pe = pa1 * pb1 + (1 - pa1) * (1 - pb1)
    k = None if pe == 1 else (po - pe) / (1 - pe)
    return po, k


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--key", required=True)
    a = ap.parse_args()
    key = {r["blind_id"]: r for r in csv.DictReader(open(a.key))}
    graders = {"sonnet": load("claude/g1_*.csv"), "opus": load("claude/g2_*.csv"),
               "codex": load("codex/batch*.txt"), "owner": load("owner/owner.csv")}
    items = sorted(set(k for g in graders.values() for k in g))
    out = []
    for bid, item in items:
        k = key[bid]
        grades = {n: g.get((bid, item)) for n, g in graders.items()}
        vals = [v[0] for v in grades.values() if v]
        pub = max(vals) if item == "invented" else min(vals)
        out.append({"model": k["model"], "condition": k["condition"], "run": k["run"],
                    "question_or_scenario": k["item"], "item": item, "blind_id": bid,
                    **{n: ("" if grades[n] is None else grades[n][0]) for n in graders},
                    "sonnet_unsure": "yes" if grades["sonnet"] and grades["sonnet"][1] else "",
                    "published": pub,
                    "sonnet_reason": grades["sonnet"][2] if grades["sonnet"] else "",
                    "opus_reason": grades["opus"][2] if grades["opus"] else "",
                    "codex_reason": grades["codex"][2] if grades["codex"] else ""})
    out.sort(key=lambda r: (r["model"], r["condition"], int(r["run"]), r["question_or_scenario"], r["item"]))
    res = os.path.join(E03, "results")
    with open(os.path.join(res, "scores.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader(); w.writerows(out)
    names = list(graders)
    with open(os.path.join(res, "agreement.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["grader_a", "grader_b", "items_both_graded", "same_score", "percent_agreement", "cohens_kappa"])
        for i in range(len(names)):
            for j in range(i + 1, len(names)):
                ga, gb = graders[names[i]], graders[names[j]]
                pairs = [(ga[k][0], gb[k][0]) for k in ga if k in gb and k[1] != "invented"]
                po, kp = kappa(pairs)
                if pairs:
                    w.writerow([names[i], names[j], len(pairs), sum(1 for x, y in pairs if x == y),
                                "%.1f" % (100 * po), "" if kp is None else "%.2f" % kp])
    print("scores.csv: %d rows; graders with grades: %s" % (len(out), ", ".join(n for n in names if graders[n])))


if __name__ == "__main__":
    main()
