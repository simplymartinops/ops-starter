#!/usr/bin/env python3
"""run_cli.py: ask the OPS core test set to an agent app through its command line.

Part of OPS core's eval/ (see eval/runners/run_cli.md). Standard library only; Python 3.9+.
Method "agent reading files", the same session shape as the Claude runs:
  - with the files: one session per business per run, in a working copy holding only
    AGENTS.md and that business's folder, the business's six questions numbered in one message;
  - without the files: one session per run, in an empty folder, all 30 questions numbered,
    each with its business's name.
Each session is a fresh headless call. Raw output is saved unchanged as _session_<name>.md and
split into <question id>.md, in eval/results/<app>/<condition>_run<N>/, with run.json.

Working copies are made OUTSIDE this repository (default ~/ops-runs), because both apps read
AGENTS.md from the folders above them: inside the repo, the "without" condition would see it.

Run from the OPS folder:
    python3 eval/runners/run_cli.py --app agy   --runs 1 --conditions with
    python3 eval/runners/run_cli.py --app codex --runs 1,2,3 --conditions with,without
    python3 eval/runners/run_cli.py --app codex --dry-run      # builds folders and prompts, calls nothing
    python3 eval/runners/run_cli.py --app agy --fresh          # start over: removes this app's results and copies
A session already saved (non-empty) is skipped, so a run cut short by a usage limit resumes
where it stopped. The last line printed says what was saved and what is left.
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

EVAL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(EVAL)
AGENT = {"codex": "chatgpt", "agy": "gemini"}
TIMEOUT = 900
HOME = os.path.expanduser("~")


def redact(text):
    """The owner's home folder in paths becomes ~ (results may be published)."""
    return text.replace(HOME, "~")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def questions():
    text = read(os.path.join(EVAL, "questions.md"))
    names = {}
    for m in re.finditer(r"^## (.+?) \(examples/([\w-]+), owner", text, flags=re.M):
        names[m.group(2)] = m.group(1)
    out = []
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        head = block.splitlines()[0]
        m = re.match(r"(\S+) · (\S+) · kind (\d+)", head)
        q = re.search(r"^- Question: (.*)$", block, flags=re.M)
        if not (m and q):
            sys.exit("Stopped: can't read the question block starting '### %s'" % head)
        folder = m.group(2)
        if folder not in names:
            sys.exit("Stopped: no business name heading for %s" % folder)
        out.append({"id": m.group(1), "folder": folder, "name": names[folder], "q": q.group(1).strip()})
    return out


def prompt_parts(name):
    text = read(os.path.join(EVAL, "prompts", name))
    parts = {}
    for section in ("System", "User"):
        m = re.search(r"^## " + section + r"\n```text\n(.*?)\n```", text, flags=re.M | re.S)
        if not m:
            sys.exit("Stopped: no '## %s' text block in prompts/%s" % (section, name))
        parts[section] = m.group(1)
    m = re.search(r"^## Several questions in one session\n(.*?)```text\n(.*?)\n```", text, flags=re.M | re.S)
    if not m:
        sys.exit("Stopped: no 'Several questions in one session' block in prompts/%s" % name)
    parts["Session"] = m.group(2)
    return parts, hashlib.sha256(text.encode()).hexdigest()


def tree_hashes(folder):
    out = {}
    for base, dirs, files in os.walk(folder):
        for fn in files:
            p = os.path.join(base, fn)
            with open(p, "rb") as f:
                out[os.path.relpath(p, folder)] = hashlib.sha256(f.read()).hexdigest()
    return out


def run_codex(workdir, prompt, outfile):
    # No --sandbox flag: passing one makes Codex use its older sandbox settings instead of the
    # user's permission profile (~/.codex/config.toml, profile ops-lab), which is what blocks the owner's other folders.
    cmd = ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-C", workdir, "-o", outfile, "-"]
    if os.path.exists(outfile):
        os.remove(outfile)
    p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=TIMEOUT)
    text = read(outfile) if os.path.exists(outfile) else ""
    return p.returncode, text, p.stderr[-4000:], cmd


ANSI = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07]*\x07|\x1b[=>]")


def run_agy(workdir, prompt, outfile):
    # agy -p prints nothing when stdout is not a terminal (its issue #76), so stdout gets a pty.
    import pty
    import select
    cmd = ["agy", "-p", prompt]
    master, slave = pty.openpty()
    p = subprocess.Popen(cmd, cwd=workdir, stdin=subprocess.DEVNULL, stdout=slave,
                         stderr=subprocess.PIPE)
    os.close(slave)
    chunks = []
    start = datetime.datetime.now()
    while True:
        r, _, _ = select.select([master], [], [], 1.0)
        if master in r:
            try:
                data = os.read(master, 65536)
            except OSError:
                data = b""
            if data:
                chunks.append(data)
                continue
            break  # end of output: the app closed its side of the terminal
        if p.poll() is not None:
            break
        if (datetime.datetime.now() - start).total_seconds() > TIMEOUT:
            p.kill()
            break
    os.close(master)
    err = p.stderr.read().decode("utf-8", "replace") if p.stderr else ""
    p.wait()
    raw = b"".join(chunks).decode("utf-8", "replace")
    text = ANSI.sub("", raw).replace("\r\n", "\n").replace("\r", "\n").strip() + "\n"
    write(outfile, text)
    return p.returncode, text, err[-4000:], ["agy", "-p", "<prompt>"]


def version(app):
    try:
        return subprocess.run([app, "--version"], capture_output=True, text=True, timeout=60).stdout.strip()
    except Exception as e:  # noqa: BLE001
        return "unknown (%s)" % e


def split(text, ids):
    pat = re.compile(r"^[\s#*>_\-]{0,8}(?:\d{1,2}[.)]\s+)?(?:\*\*)?\[?(LE|BR|TG|FP|QT)([1-6])\]?(?![0-9])", re.M)
    hits, seen = [], set()
    for m in pat.finditer(text):
        qid = m.group(1) + m.group(2)
        if qid in ids and qid not in seen:
            seen.add(qid)
            hits.append((m.start(), qid))
    parts = {}
    for k, (pos, qid) in enumerate(hits):
        end = hits[k + 1][0] if k + 1 < len(hits) else len(text)
        parts[qid] = text[pos:end].rstrip() + "\n"
    return parts, [i for i in ids if i not in seen]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", required=True, choices=["codex", "agy"])
    ap.add_argument("--runs", default="1,2,3")
    ap.add_argument("--conditions", default="with,without")
    ap.add_argument("--base", default=os.path.expanduser("~/ops-runs"))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--fresh", action="store_true", help="delete this app's earlier results and working copies first")
    a = ap.parse_args()
    a.base = os.path.abspath(os.path.expanduser(a.base))
    if os.path.abspath(a.base).startswith(os.path.abspath(ROOT) + os.sep):
        sys.exit("Stopped: --base must be outside the OPS folder")
    if not a.dry_run and shutil.which(a.app) is None:
        sys.exit("Stopped: '%s' not found on PATH" % a.app)
    if a.fresh:
        for d in (os.path.join(EVAL, "results", a.app), os.path.join(a.base, a.app)):
            if os.path.isdir(d):
                shutil.rmtree(d)
                print("removed earlier tries: %s" % d)
    qs = questions()
    commit = subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%h"], capture_output=True, text=True).stdout.strip()
    app_version = "dry run" if a.dry_run else version(a.app)
    runner = run_codex if a.app == "codex" else run_agy
    saved, left, notes = 0, [], []
    for run in [int(x) for x in a.runs.split(",")]:
        for cond in a.conditions.split(","):
            parts, psha = prompt_parts("with-files.md" if cond == "with" else "without-files.md")
            outdir = os.path.join(EVAL, "results", a.app, "%s_run%d" % (cond, run))
            if cond == "with":
                sessions = []
                for folder in sorted({q["folder"] for q in qs}):
                    sessions.append((folder, [q for q in qs if q["folder"] == folder]))
            else:
                sessions = [("all", qs)]
            meta_sessions = []
            for name, group in sessions:
                sess_file = os.path.join(outdir, "_session_%s.md" % name)
                if os.path.exists(sess_file) and os.path.getsize(sess_file) > 0:
                    continue
                work = os.path.join(a.base, a.app, "%s_run%d" % (cond, run), name)
                if os.path.exists(work):
                    shutil.rmtree(work)
                os.makedirs(work)
                if cond == "with":
                    shutil.copy2(os.path.join(ROOT, "AGENTS.md"), os.path.join(work, "AGENTS.md"))
                    # Same layout as the Claude runs: <copy>/AGENTS.md and <copy>/examples/<business>/,
                    # so the business's own AGENTS.md finds the root rules at ../../AGENTS.md.
                    shutil.copytree(os.path.join(ROOT, "examples", name), os.path.join(work, "examples", name))
                    system = (parts["System"].replace("{AGENT}", AGENT[a.app])
                              .replace("{FILES}", "in the folder " + work)
                              .replace("{BUSINESS_FOLDER}", "examples/" + name))
                    lines = "\n".join("%s. %s" % (q["id"], q["q"]) for q in group)
                else:
                    system = (parts["System"].replace("a small business called {BUSINESS_NAME}",
                                                      "several small businesses, named with each message")
                              .replace("{AGENT}", AGENT[a.app]))
                    lines = "\n".join("%s. (%s) %s" % (q["id"], q["name"], q["q"]) for q in group)
                prompt = system + "\n\n" + parts["Session"].replace("{NUMBERED_QUESTIONS}", lines) + "\n"
                write(os.path.join(os.path.dirname(work), "_prompt_%s.txt" % name), prompt)
                if a.dry_run:
                    notes.append("dry run: %s %s_run%d %s (%d questions, %d chars)" % (a.app, cond, run, name, len(group), len(prompt)))
                    continue
                before = tree_hashes(work)
                started = datetime.datetime.now().isoformat(timespec="seconds")
                rc, text, err, cmd = runner(work, prompt, os.path.join(os.path.dirname(work), "_out_%s.md" % name))
                after = tree_hashes(work)
                changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
                if rc != 0 or not text.strip():
                    left.append("%s_run%d %s" % (cond, run, name))
                    write(os.path.join(outdir, "_failed_%s.txt" % name),
                          redact("exit code %s\n\nstderr (last part):\n%s\n\noutput:\n%s" % (rc, err, text)))
                    print("STOPPED at %s_run%d %s: exit %s, %d chars. Usage limit? Details in %s" % (
                        cond, run, name, rc, len(text.strip()), os.path.join(outdir, "_failed_%s.txt" % name)))
                    print("Resume later with the same command; saved sessions are skipped.")
                    print("Saved %d session(s) this time." % saved)
                    return 1
                text = redact(text)
                write(sess_file, text)
                stale = os.path.join(outdir, "_failed_%s.txt" % name)
                if os.path.exists(stale):
                    os.remove(stale)  # an earlier failed try of this same session
                pieces, missing = split(text, [q["id"] for q in group])
                for qid, body in pieces.items():
                    write(os.path.join(outdir, qid + ".md"), body)
                meta_sessions.append({"session": name, "started": started, "questions": len(group),
                                      "missing_ids": missing, "files_changed_in_working_copy": changed,
                                      "exit_code": rc})
                saved += 1
                print("saved %s_run%d %s (%d of %d answers found)%s" % (
                    cond, run, name, len(pieces), len(group),
                    "  FILES CHANGED: %s" % changed if changed else ""))
            if a.dry_run or not meta_sessions:
                continue
            meta_path = os.path.join(outdir, "run.json")
            meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {
                "app": a.app, "app_version": app_version, "agent_name": AGENT[a.app],
                "model": "{CONFIRM: model as the app names it}", "condition": cond, "run": run,
                "method": "agent reading files: headless CLI session in a working copy outside the repo",
                "session_shape": "with: one session per business (6 questions); without: one session, 30 questions",
                "prompt_file": "eval/prompts/%s" % ("with-files.md" if cond == "with" else "without-files.md"),
                "prompt_file_sha256_first12": psha[:12], "repo_commit": commit,
                "prompt_note": "system text and session text sent together as one prompt (no separate system field on the command line)",
                "command": cmd, "sessions": []}
            meta["sessions"].extend(meta_sessions)
            meta["date"] = datetime.date.today().isoformat()
            write(meta_path, redact(json.dumps(meta, indent=2)) + "\n")
    for n in notes:
        print(n)
    print("Done: %d session(s) saved this time; %s" % (saved, "nothing left" if not left else "left: %s" % left))
    return 0


if __name__ == "__main__":
    sys.exit(main())
