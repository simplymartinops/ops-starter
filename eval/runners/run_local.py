#!/usr/bin/env python3
"""run_local.py: ask the OPS core test set to a model running in Ollama on your own computer.

Part of OPS core's eval/ (see eval/README.md). Standard library only; nothing leaves the computer.

It reads eval/questions.md and the two prompts in eval/prompts/, then for each condition
(with the files, without the files) and each run, asks every question in its own call,
with the files pasted into the system message (the method "files pasted into a prompt").
Every raw reply is saved, one file per question:

    eval/results/<model>/<condition>_run<N>/<question id>.md
    eval/results/<model>/<condition>_run<N>/run.json   (model, digest, dates, settings, prompt fingerprints)

Run from the OPS folder:
    python3 eval/runners/run_local.py --model qwen3:8b
    python3 eval/runners/run_local.py --model qwen3:8b --runs 3 --conditions with,without
    python3 eval/runners/run_local.py --model none --stand-in      # no model: checks the layout only

The last line it prints names the results folder and the count of replies saved.
Running the same line again resumes: a question whose reply file already exists is skipped.
A call that times out is tried twice more, 30 s apart; after the third failure a marked [NO REPLY ...] file is saved and the run goes on.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

EVAL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(EVAL)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def questions():
    text = read(os.path.join(EVAL, "questions.md"))
    out = []
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        head = block.splitlines()[0]
        m = re.match(r"(\S+) · (\S+) · kind (\d+)", head)
        q = re.search(r"^- Question: (.*)$", block, flags=re.M)
        if not (m and q):
            sys.exit(f"Stopped: can't read the question block starting '### {head}'")
        out.append({"id": m.group(1), "folder": m.group(2), "kind": int(m.group(3)), "q": q.group(1).strip()})
    return out


def prompt(name):
    text = read(os.path.join(EVAL, "prompts", name))
    parts = {}
    for section in ("System", "User"):
        m = re.search(r"^## " + section + r"\n```text\n(.*?)\n```", text, flags=re.M | re.S)
        if not m:
            sys.exit(f"Stopped: no '## {section}' text block in prompts/{name}")
        parts[section] = m.group(1)
    return parts, hashlib.sha256(text.encode()).hexdigest()


def business_name(folder):
    first = read(os.path.join(ROOT, "examples", folder, "AGENTS.md")).splitlines()[0]
    return first.lstrip("# ").strip()


def pasted_files(folder):
    paths = ["AGENTS.md"]
    base = os.path.join("examples", folder)
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, base)):
        dirnames.sort()
        for n in sorted(filenames):
            if n.endswith(".md"):
                paths.append(os.path.relpath(os.path.join(dirpath, n), ROOT))
    return "\n\n".join(f"=== {p} ===\n{read(os.path.join(ROOT, p))}" for p in paths)


def ask(url, model, system, user, think, num_ctx):
    body = {"model": model, "stream": False, "options": {"num_ctx": num_ctx},
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    if not think:
        body["think"] = False
    req = urllib.request.Request(url + "/api/chat", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)["message"]["content"]


def ask_with_retry(url, model, system, user, think, num_ctx, tries=3):
    """Ask; on a timeout or connection error wait and try again. After the last try, return a marked no-reply."""
    last = None
    for n in range(1, tries + 1):
        try:
            return ask(url, model, system, user, think, num_ctx), None
        except Exception as e:  # timeout, refused connection, HTTP error
            last = f"{e.__class__.__name__}: {e}"
            print(f"  try {n} of {tries} failed ({last})", flush=True)
            if n < tries:
                time.sleep(30)
    return f"[NO REPLY: {tries} tries failed; last error {last}]", last


def model_digest(url, model):
    try:
        with urllib.request.urlopen(url + "/api/tags", timeout=30) as r:
            for m in json.load(r).get("models", []):
                if model in (m.get("name"), m.get("model")) or m.get("name") == model + ":latest":
                    return m.get("digest", "unknown")
    except Exception as e:  # reported, not fatal
        return f"unknown ({e.__class__.__name__})"
    return "unknown (not listed)"


def main():
    a = argparse.ArgumentParser(description="Ask the OPS core test set to an Ollama model.")
    a.add_argument("--model", required=True, help="the model's name in Ollama, for example qwen3:8b")
    a.add_argument("--runs", type=int, default=3)
    a.add_argument("--conditions", default="with,without")
    a.add_argument("--agent", default="local", help="the agent name the prompt gives it")
    a.add_argument("--url", default="http://127.0.0.1:11434")
    a.add_argument("--think", action="store_true", help="let a thinking model think (off by default)")
    a.add_argument("--num-ctx", type=int, default=16384,
                   help="context window in tokens; the pasted files are about 7,000 tokens, and a smaller window silently cuts them off")
    a.add_argument("--out", default=os.path.join(EVAL, "results"))
    a.add_argument("--stand-in", action="store_true", help="no model: write placeholder replies to check the layout")
    o = a.parse_args()

    qs = questions()
    conds = [c.strip() for c in o.conditions.split(",") if c.strip()]
    for c in conds:
        if c not in ("with", "without"):
            sys.exit(f"Stopped: unknown condition '{c}' (use with, without)")
    prompts = {"with": prompt("with-files.md"), "without": prompt("without-files.md")}
    slug = re.sub(r"[^A-Za-z0-9._-]+", "-", o.model)
    digest = "stand-in" if o.stand_in else model_digest(o.url, o.model)
    total = 0
    skipped = 0
    failed = []
    last = None
    for c in conds:
        (p, p_hash) = prompts[c]
        for run in range(1, o.runs + 1):
            folder = os.path.join(o.out, slug, f"{c}_run{run}")
            os.makedirs(folder, exist_ok=True)
            started = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
            skipped_here = skipped
            for q in qs:
                target = os.path.join(folder, q["id"] + ".md")
                if os.path.exists(target) and os.path.getsize(target) > 0 and not o.stand_in:
                    skipped += 1
                    continue
                name = business_name(q["folder"])
                if c == "with":
                    system = (p["System"].replace("{AGENT}", o.agent)
                              .replace("{FILES}", "pasted at the end of this message, each headed by its path")
                              .replace("{BUSINESS_FOLDER}", "examples/" + q["folder"]))
                    system += "\n\n" + pasted_files(q["folder"])
                else:
                    system = p["System"].replace("{AGENT}", o.agent).replace("{BUSINESS_NAME}", name)
                user = p["User"].replace("{QUESTION}", q["q"])
                if o.stand_in:
                    reply, err = "STAND-IN REPLY (no model was asked)", None
                else:
                    reply, err = ask_with_retry(o.url, o.model, system, user, o.think, o.num_ctx)
                if err:
                    failed.append(f"{c}_run{run}/{q['id']}")
                with open(target, "w", encoding="utf-8") as f:
                    f.write(reply)
                total += 1
                print(f"{c} run {run} {q['id']} saved", flush=True)
            prior = {}
            if os.path.exists(os.path.join(folder, "run.json")):
                prior = json.load(open(os.path.join(folder, "run.json"), encoding="utf-8"))
            meta = {"model": o.model, "digest": digest, "condition": c, "run": run,
                    "method": "files pasted into the system message" if c == "with" else "business name and question only",
                    "agent_name": o.agent, "think": o.think, "num_ctx": o.num_ctx, "one_question_per_call": True,
                    "started": prior.get("started", started), "resumed": skipped > skipped_here,
                    "finished": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                    "prompt_file_sha256_first12": p_hash[:12], "questions": len(qs), "stand_in": o.stand_in,
                    "runner": "eval/runners/run_local.py"}
            with open(os.path.join(folder, "run.json"), "w", encoding="utf-8") as f:
                json.dump(meta, f, indent=2)
            last = folder
    if failed:
        print("No reply after 3 tries (saved as [NO REPLY ...], graded 0 and listed): " + ", ".join(failed))
    print(f"Done: {total} new replies saved, {skipped} already there, {len(failed)} with no reply, under {os.path.relpath(os.path.join(o.out, slug), ROOT)} (last folder {os.path.basename(last)})")


if __name__ == "__main__":
    main()
