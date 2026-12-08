#!/usr/bin/env python3
"""public_scan.py - check a folder before anything in it goes public.

Version 1.1 (8 Dec 2026): the terms file is given by --terms or the
OPS_SCAN_TERMS environment variable.

Usage:
    python3 public_scan.py --terms <your private terms file> <folder to check>
    OPS_SCAN_TERMS=<your private terms file> python3 public_scan.py <folder>

It reads every text file in the folder (skipping .git) and reports:
  - any word from the private terms file (client names, people, places),
  - customer codes: two capital letters then two digits, the default;
    set OPS_SCAN_CODE to your own regular expression,
  - email addresses and phone numbers,
  - home-folder paths on a Mac (the Users folder) and tailnet addresses (.ts.net, 100.x.x.x),
  - things that look like keys or tokens,
  - long ID-like strings (account and location IDs and the like).

The private terms file holds one term per line (customer names, people,
places, anything that must never go public), '#' for comments. Keep it
outside the folder you check, and never share it. Exit code 0 = clean, 1 = findings, 2 = setup problem.
"""
import os
import re
import sys

TERMS_FILE = None  # set in main() from --terms or OPS_SCAN_TERMS
SKIP_DIRS = {".git"}
TEXT_EXT = {".md", ".txt", ".py", ".sh", ".js", ".html", ".css", ".json",
            ".yml", ".yaml", ".csv", ".toml", ".svg", ""}

PATTERNS = [
    ("customer code", re.compile(os.environ.get("OPS_SCAN_CODE", r"\b[A-Z]{2}\d{2}\b"))),
    ("email address", re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")),
    ("phone number", re.compile(r"(?<!\d)(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}(?!\d)")),
    ("home-folder path", re.compile(r"/[U]sers/[\w.-]+")),
    ("tailnet address", re.compile(r"[\w-]+\.ts\.net|\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b")),
    ("key or token", re.compile(r"\b(?:sk|pk|rk|ghp|gho|github_pat|xox[abp]|AKIA)[-_][A-Za-z0-9_-]{8,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|\bBearer\s+[A-Za-z0-9._-]{16,}")),
    ("long ID-like string", re.compile(r"\b(?=[A-Za-z0-9]{20,}\b)(?=[A-Za-z0-9]*\d)(?=[A-Za-z0-9]*[A-Za-z])[A-Za-z0-9]{20,}\b")),
]

# Placeholders the public files are allowed to carry.
ALLOWED = [re.compile(r"\{[^}]*\}")]


def load_terms():
    if not TERMS_FILE or not os.path.isfile(TERMS_FILE):
        return None
    terms = []
    with open(TERMS_FILE, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line and not line.startswith("#"):
                terms.append(line)
    return terms


def text_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = os.path.join(dirpath, name)
            if os.path.splitext(name)[1].lower() in TEXT_EXT:
                yield path
            else:
                yield path + "\0binary"


def main():
    global TERMS_FILE
    args = sys.argv[1:]
    TERMS_FILE = os.environ.get("OPS_SCAN_TERMS")
    if len(args) == 3 and args[0] == "--terms":
        TERMS_FILE = os.path.expanduser(args[1])
        args = args[2:]
    if len(args) != 1 or not os.path.isdir(args[0]):
        print("Usage: python3 public_scan.py --terms <terms file> <folder to check>")
        return 2
    root = os.path.abspath(args[0])
    terms = load_terms()
    if terms is None:
        print(f"Stopped: the private terms file is missing: {TERMS_FILE}")
        print("Give it with --terms <file> or OPS_SCAN_TERMS: one customer name, person or place per line.")
        return 2
    term_res = [(t, re.compile(r"(?i)(?<!\w)" + re.escape(t) + r"(?!\w)")) for t in terms]

    findings = []
    binaries = []
    for path in text_files(root):
        if path.endswith("\0binary"):
            binaries.append(os.path.relpath(path[:-7], root))
            continue
        rel = os.path.relpath(path, root)
        try:
            with open(path, encoding="utf-8") as fh:
                lines = fh.readlines()
        except UnicodeDecodeError:
            binaries.append(rel)
            continue
        for n, line in enumerate(lines, 1):
            check = line
            for allowed in ALLOWED:
                check = allowed.sub("", check)
            for term, rx in term_res:
                if rx.search(check):
                    findings.append((rel, n, "private term", term))
            for label, rx in PATTERNS:
                for m in rx.finditer(check):
                    findings.append((rel, n, label, m.group(0)))

    for rel, n, label, hit in findings:
        print(f"{rel}:{n}: {label}: {hit}")
    if binaries:
        print("Not text, so not scanned (look at these yourself):")
        for rel in binaries:
            print(f"  {rel}")
    if findings:
        print(f"\nNOT CLEAN: {len(findings)} finding(s). Fix them before anything goes public.")
        return 1
    print(f"Clean: no findings in {root}" + (" (check the files listed above by eye)" if binaries else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
