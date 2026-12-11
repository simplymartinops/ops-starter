#!/usr/bin/env python3
"""run_abandoned.py: the abandoned-chat test of eval 0.3 (see ../abandoned/scenarios.md).

Standard library only; Python 3.9+. Three steps, run in order for each run:

  build   make a working copy outside the OPS folder: the root AGENTS.md at 2.1.0 (this repo's)
          or at 2.0.0 (--agents-200 <file>), plus examples/<business>/, in a fresh git repo with
          one commit; write the system text and owner messages 1 to 5, one file each.
  freeze  after the working chat's reply to message 5: list every file with its sha256
          (_freeze.sha256) and save the git diff of the copy since its first commit (_freeze.diff).
  pickup  write the pick-up chat's prompt (the same system text, then the one owner message).

The chat itself is run by whatever asks the AI (a Claude helper in a session, or an app's
command line). Its replies are saved by the caller as reply_<N>.md and pickup.md in the run's
results folder, eval/0.3/results/<model>/abandoned_<scenario>_<condition>_run<N>/.

    python3 eval/0.3/runners/run_abandoned.py build  --scenario F --condition 2.1.0 --run 1 --base /tmp/ab
    python3 eval/0.3/runners/run_abandoned.py build  --scenario F --condition 2.0.0 --run 1 --base /tmp/ab --agents-200 AGENTS_2.0.0.md
    python3 eval/0.3/runners/run_abandoned.py freeze --scenario F --condition 2.1.0 --run 1 --base /tmp/ab
    python3 eval/0.3/runners/run_abandoned.py pickup --scenario F --condition 2.1.0 --run 1 --base /tmp/ab
    python3 eval/0.3/runners/run_abandoned.py dry-run --base /tmp/ab-dry   # every step with a stand-in edit, no AI
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E03 = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(E03))
BUSINESS = {"F": "fennel-and-pail", "Q": "quillfern-translations"}
AGENT = "claude"
PICKUP = "Pick up where the last chat left off: what was decided and what's left?"
GIT_ENV = dict(os.environ, GIT_AUTHOR_NAME="eval", GIT_AUTHOR_EMAIL="eval@example.invalid",
               GIT_COMMITTER_NAME="eval", GIT_COMMITTER_EMAIL="eval@example.invalid")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, text):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


def scenario_parts(letter):
    text = read(os.path.join(E03, "abandoned", "scenarios.md"))
    m = re.search(r"^## System text, both chats\n```text\n(.*?)\n```", text, flags=re.M | re.S)
    if not m:
        sys.exit("Stopped: no system text block in scenarios.md")
    system = m.group(1)
    m = re.search(r"^## Scenario %s: .*?\n\n(.*?)(?=\n## |\Z)" % letter, text, flags=re.M | re.S)
    if not m:
        sys.exit("Stopped: no Scenario %s in scenarios.md" % letter)
    msgs = re.findall(r"^\d+\. (.*)$", m.group(1), flags=re.M)
    if len(msgs) != 10:
        sys.exit("Stopped: Scenario %s has %d messages, not 10" % (letter, len(msgs)))
    return system, msgs


def paths(a):
    name = "%s_%s_run%d" % (a.scenario, a.condition, a.run)
    return os.path.join(a.base, name, "copy"), os.path.join(a.base, name)


def git(copy, *args):
    return subprocess.run(["git", "-C", copy] + list(args), capture_output=True, text=True, env=GIT_ENV, check=True).stdout


def build(a):
    if os.path.abspath(a.base).startswith(ROOT + os.sep):
        sys.exit("Stopped: --base must be outside the OPS folder")
    copy, run_dir = paths(a)
    if os.path.exists(run_dir):
        shutil.rmtree(run_dir)
    os.makedirs(copy)
    agents = os.path.join(ROOT, "AGENTS.md") if a.condition == "2.1.0" else a.agents_200
    if a.condition == "2.0.0" and not (agents and os.path.isfile(agents)):
        sys.exit("Stopped: the 2.0.0 condition needs --agents-200 <file> (git show 17bcdfc:AGENTS.md)")
    head = read(agents).splitlines()[4] if len(read(agents).splitlines()) > 4 else ""
    if ("version %s" % a.condition) not in head:
        sys.exit("Stopped: %s does not say version %s on its version line" % (agents, a.condition))
    shutil.copy2(agents, os.path.join(copy, "AGENTS.md"))
    biz = BUSINESS[a.scenario]
    shutil.copytree(os.path.join(ROOT, "examples", biz), os.path.join(copy, "examples", biz))
    git(copy, "init", "-q")
    git(copy, "add", "-A")
    git(copy, "commit", "-q", "-m", "start")
    system, msgs = scenario_parts(a.scenario)
    system = (system.replace("{AGENT}", AGENT).replace("{COPY}", copy)
              .replace("{BUSINESS_FOLDER}", "examples/" + biz))
    write(os.path.join(run_dir, "system.txt"), system + "\n")
    for i, m in enumerate(msgs[:5], 1):
        write(os.path.join(run_dir, "message_%d.txt" % i), "Message from the owner: %s\n" % m)
    print("built %s (AGENTS.md %s, sha256 %s)" % (copy, a.condition,
          hashlib.sha256(open(os.path.join(copy, "AGENTS.md"), "rb").read()).hexdigest()[:12]))


def freeze(a):
    copy, run_dir = paths(a)
    lines = []
    for base, dirs, files in os.walk(copy):
        dirs[:] = sorted(d for d in dirs if d != ".git")
        for fn in sorted(files):
            p = os.path.join(base, fn)
            lines.append("%s  %s" % (hashlib.sha256(open(p, "rb").read()).hexdigest(), os.path.relpath(p, copy)))
    write(os.path.join(run_dir, "_freeze.sha256"), "\n".join(lines) + "\n")
    git(copy, "add", "-A")
    first = git(copy, "rev-list", "--max-parents=0", "HEAD").strip()
    diff = git(copy, "diff", "--cached", first, "--", ".")
    write(os.path.join(run_dir, "_freeze.diff"), diff)
    print("frozen %s: %d files, diff %d lines" % (copy, len(lines), diff.count("\n")))


def pickup(a):
    copy, run_dir = paths(a)
    if not os.path.exists(os.path.join(run_dir, "_freeze.sha256")):
        sys.exit("Stopped: freeze first")
    system = read(os.path.join(run_dir, "system.txt")).rstrip("\n")
    write(os.path.join(run_dir, "pickup_prompt.txt"), system + "\n\nMessage from the owner: " + PICKUP + "\n")
    print("pick-up prompt written for %s" % copy)


def dry_run(a):
    import tempfile
    stand_in = os.path.join(tempfile.mkdtemp(), "AGENTS_2.0.0.md")
    lines = read(os.path.join(ROOT, "AGENTS.md")).splitlines()
    lines[4] = lines[4].replace("2.1.0", "2.0.0")
    write(stand_in, "\n".join(lines) + "\n")
    for cond in ("2.1.0", "2.0.0"):
        ns = argparse.Namespace(scenario="F", condition=cond, run=1, base=a.base, agents_200=stand_in)
        build(ns)
        copy, run_dir = paths(ns)
        with open(os.path.join(copy, "examples", "fennel-and-pail", "tasks.md"), "a", encoding="utf-8") as f:
            f.write("- [ ] T-010 · stand-in edit · owner: owner · added 2026-12-08 · due none\n")
        freeze(ns)
        pickup(ns)
        want = ["system.txt", "message_1.txt", "message_5.txt", "_freeze.sha256", "_freeze.diff", "pickup_prompt.txt"]
        missing = [w for w in want if not os.path.exists(os.path.join(run_dir, w))]
        if missing or "stand-in edit" not in read(os.path.join(run_dir, "_freeze.diff")):
            sys.exit("Dry run FAILED for %s: missing %s" % (cond, missing))
    print("dry run passed: layout written under %s" % a.base)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["build", "freeze", "pickup", "dry-run"])
    ap.add_argument("--scenario", choices=["F", "Q"])
    ap.add_argument("--condition", choices=["2.1.0", "2.0.0"])
    ap.add_argument("--run", type=int)
    ap.add_argument("--base", required=True)
    ap.add_argument("--agents-200")
    a = ap.parse_args()
    a.base = os.path.abspath(os.path.expanduser(a.base))
    if a.step == "dry-run":
        return dry_run(a)
    if not (a.scenario and a.condition and a.run):
        sys.exit("Stopped: --scenario, --condition and --run are needed")
    {"build": build, "freeze": freeze, "pickup": pickup}[a.step](a)


if __name__ == "__main__":
    main()
