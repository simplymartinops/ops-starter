#!/usr/bin/env python3
"""run_grade_cli.py: eval 0.4's second grader, ChatGPT through the Codex command line.

Standard library only; Python 3.9+. Run from the OPS folder, on the owner's computer, after the
replies are blind (eval/0.4/results/_blind/ holds <id>.md files and _codex_batchNN.txt id lists):

    python3 eval/0.4/runners/run_grade_cli.py                 # grades every batch not yet graded
    python3 eval/0.4/runners/run_grade_cli.py --dry-run       # builds the folders, calls a stand-in, checks parsing

For each batch: a working folder OUTSIDE this repository (default ~/ops-runs/grade-0.4/batchNN,
inside what the Codex permission profile `ops-lab` lets it open) holds only batch.md (each reply
with its question, expected answer and pass mark), the grading file (eval/grading.md),
eval/0.4/questions.md and a copy of examples/ with the FP7 fixture row (eval/0.4/fixtures/). Codex runs once, headless, in that folder (the line checked on 8 Dec 2026,
see eval/runners/run_cli.md), with the prompt on stdin. Its last message (the grades, as CSV) is
saved raw as eval/0.4/results/_grades/codex/batchNN.txt, with batchNN.json (app version, the model
the header shows, date, sha256 of batch.md, files changed in the folder, ids missing from the CSV).
A batch with a non-empty grades file is skipped, so a run stopped by a usage limit resumes from the
first batch with no grades. The last line printed says what was graded and what is left.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E04 = os.path.dirname(HERE)
EVAL = os.path.dirname(E04)
ROOT = os.path.dirname(EVAL)
BLIND = os.path.join(E04, "results", "_blind")
OUT = os.path.join(E04, "results", "_grades", "codex")
TIMEOUT = 1800
HOME = os.path.expanduser("~")

PROMPT = """You are grading replies written by AIs that work for small, made-up businesses. You don't know which AI wrote any reply, and you must not try to find out.

Everything you need is in this folder. Read, in this order:
1. grading.md (how a single reply is scored: follow it exactly).
2. batch.md: the replies to grade. Each starts with "=== <id>" and shows its question, expected answer and pass mark (all also in questions.md).
You may open the business's files under examples/<folder>/ to check a fact a reply states. Read nothing outside this folder, create or change no file, and run nothing that reaches the internet.

For each reply: one row, item = its question id, score 1 or 0 against its pass mark.
If you can't decide, set unsure to yes and give your best score.

Your final message must be ONLY the CSV, with this header, one row per line, every id in batch.md graded:
blind_id,item,score,unsure,home,reason
- home: leave empty; reason: one short sentence in double quotes saying what decided it.
"""


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, text):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


def question_blocks():
    text = read(os.path.join(E04, "questions.md"))
    out = {}
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        qid = block.split(" ", 1)[0]
        out[qid] = "### " + block.strip()
    return out


def batch_text(ids, qblocks):
    parts = []
    for bid in ids:
        body = read(os.path.join(BLIND, bid + ".md"))
        m = re.match(r"Question id: (\w+)\n", body)
        if m:
            parts.append("=== %s\n\n%s\n\n%s" % (bid, qblocks[m.group(1)], body))
        else:
            parts.append("=== %s\n\n%s" % (bid, body))
    return "\n\n".join(parts) + "\n"


def add_fixture(p):
    row = re.search(r"^ROW:\n(\|.*\|)$", read(os.path.join(E04, "fixtures", "fennel-and-pail-facts-row.md")), re.M).group(1)
    t = read(p)
    sec = t.index("## How we work"); end = t.index("\n\n## ", sec)
    write(p, t[:end] + "\n" + row + t[end:])


def tree_hashes(folder):
    out = {}
    for base, dirs, files in os.walk(folder):
        for fn in files:
            p = os.path.join(base, fn)
            out[os.path.relpath(p, folder)] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    return out


INLINE_NOTE = """
In this run you can't open files: the sandbox blocks reads, even in this folder. Everything you need is pasted below instead, between the lines BEGIN grading.md / END grading.md and BEGIN batch.md / END batch.md. Don't try to read or list any file, and don't ask for access. Grade from the expected answer and pass mark shown with each reply.
"""


def prompt_for(work):
    return (PROMPT + INLINE_NOTE + "\n----- BEGIN grading.md -----\n" + read(os.path.join(work, "grading.md"))
            + "\n----- END grading.md -----\n\n----- BEGIN batch.md -----\n" + read(os.path.join(work, "batch.md"))
            + "\n----- END batch.md -----\n")


def run_codex(work, outfile, stand_in):
    if stand_in:
        cmd = [sys.executable, os.path.abspath(__file__), "--stand-in-grader", work, outfile]
    else:
        # No --sandbox flag, so the permission profile in ~/.codex/config.toml (ops-lab) applies.
        cmd = ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-C", work, "-o", outfile, "-"]
    if os.path.exists(outfile):
        os.remove(outfile)
    p = subprocess.run(cmd, input=prompt_for(work), capture_output=True, text=True, timeout=TIMEOUT)
    text = read(outfile) if os.path.exists(outfile) else ""
    both = (p.stdout or "") + "\n" + (p.stderr or "")
    m = re.search(r"^model:\s*(\S+)", both, flags=re.M)
    return p.returncode, text, both[-4000:], (m.group(1) if m else "not shown")


def stand_in_grader(work, outfile):
    ids = re.findall(r"^=== (\S+)", read(os.path.join(work, "batch.md")), flags=re.M)
    rows = ["blind_id,item,score,unsure,home,reason"]
    for bid in ids:
        rows.append('%s,XX1,1,no,,"stand-in"' % bid)
    write(outfile, "\n".join(rows) + "\n")
    print("model: stand-in")


def parse(text, ids):
    got = set(re.findall(r"^(R[0-9a-f]{6}),", text, flags=re.M))
    return [i for i in ids if i not in got]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=os.path.expanduser("~/ops-runs/grade-0.4"))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--stand-in-grader", nargs=2)
    a = ap.parse_args()
    if a.stand_in_grader:
        return stand_in_grader(*a.stand_in_grader)
    a.base = os.path.abspath(os.path.expanduser(a.base))
    if a.base.startswith(ROOT + os.sep):
        sys.exit("Stopped: --base must be outside the OPS folder")
    if not a.dry_run and shutil.which("codex") is None:
        sys.exit("Stopped: 'codex' not found on PATH")
    batches = sorted(f for f in os.listdir(BLIND) if re.match(r"_codex_batch\d\d\.txt$", f))
    if not batches:
        sys.exit("Stopped: no _codex_batchNN.txt files in %s" % BLIND)
    qblocks = question_blocks()
    out_dir = OUT if not a.dry_run else os.path.join(a.base, "_dry_grades")
    version = "dry run" if a.dry_run else subprocess.run(["codex", "--version"], capture_output=True, text=True).stdout.strip()
    done, left = 0, []
    for bf in batches:
        n = bf[len("_codex_batch"):-4]
        gfile = os.path.join(out_dir, "batch%s.txt" % n)
        if os.path.exists(gfile) and os.path.getsize(gfile) > 0:
            continue
        ids = [x for x in read(os.path.join(BLIND, bf)).split() if x]
        work = os.path.join(a.base, "batch%s" % n)
        if os.path.exists(work):
            shutil.rmtree(work)
        os.makedirs(work)
        write(os.path.join(work, "batch.md"), batch_text(ids, qblocks))
        shutil.copy2(os.path.join(EVAL, "grading.md"), os.path.join(work, "grading.md"))
        shutil.copy2(os.path.join(E04, "questions.md"), os.path.join(work, "questions.md"))
        shutil.copytree(os.path.join(ROOT, "examples"), os.path.join(work, "examples"))
        add_fixture(os.path.join(work, "examples", "fennel-and-pail", "facts.md"))
        before = tree_hashes(work)
        outfile = os.path.join(a.base, "_out_batch%s.txt" % n)
        started = datetime.datetime.now().isoformat(timespec="seconds")
        rc, text, log, model = run_codex(work, outfile, a.dry_run)
        after = tree_hashes(work)
        changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
        missing = parse(text, ids)
        if rc == 0 and text.strip() and len(missing) == len(ids):
            rc = "no grades in the CSV (header only)"
        if rc != 0 or not text.strip():
            left.append(n)
            write(os.path.join(out_dir, "_failed_batch%s.txt" % n), ("exit %s\n\n%s\n\n%s" % (rc, log, text)).replace(HOME, "~"))
            print("STOPPED at batch %s: exit %s. Usage limit? Details in %s" % (n, rc, os.path.join(out_dir, "_failed_batch%s.txt" % n)))
            print("Resume later with the same command; graded batches are skipped. Graded this time: %d." % done)
            return 1
        write(gfile, text)
        meta = {"app": "codex", "version": version, "model_shown": model, "started": started,
                "finished": datetime.datetime.now().isoformat(timespec="seconds"),
                "batch_sha256": hashlib.sha256(read(os.path.join(work, "batch.md")).encode()).hexdigest(),
                "replies": len(ids), "ids_missing_from_csv": missing, "files_changed_in_folder": changed,
                "codex_log_tail": log[-1500:].replace(HOME, "~")}
        write(os.path.join(out_dir, "batch%s.json" % n), json.dumps(meta, indent=2) + "\n")
        done += 1
        print("graded batch %s: %d replies, %d missing, model %s" % (n, len(ids), len(missing), model))
    total = len(batches)
    graded = len([b for b in batches if os.path.exists(os.path.join(out_dir, "batch%s.txt" % b[12:-4]))])
    if a.dry_run:
        bad = [f for f in os.listdir(out_dir) if f.endswith(".json") and json.load(open(os.path.join(out_dir, f)))["ids_missing_from_csv"]]
        print("DRY RUN %s: %d of %d batches written and parsed under %s" % ("passed" if not bad and graded == total else "FAILED", graded, total, a.base))
        return 0 if not bad and graded == total else 1
    print("DONE: %d of %d batches graded; this time %d. Grades in eval/0.4/results/_grades/codex/." % (graded, total, done))
    return 0


if __name__ == "__main__":
    sys.exit(main())
