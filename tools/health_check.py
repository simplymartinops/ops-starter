#!/usr/bin/env python3
"""Health check for one business folder (OPS starter).

It reads the folder's working files (AGENTS.md, facts.md, tasks.md, rules.md,
lessons.md, approvals.md, checklist.md, plans/*.md, handoff/*.md; any that are
missing are simply skipped) and looks for five kinds of problem:

  1. A fact in facts.md copied word for word into tasks, rules, lessons or checklist.
  2. A task in tasks.md with no owner.
  3. A "Waiting on someone" item older than 14 days.
  4. A fact in facts.md whose date is more than 183 days old.
  5. A link to a file or folder that does not exist.

It also counts the {placeholders} still left to fill (this is information, not a
problem). It only reads; it never changes a file. It always exits with 0.

Run:   python3 tools/health_check.py [folder]            (default: this folder)
Test:  python3 tools/health_check.py [folder] --today 2026-12-11
"""

import datetime
import glob
import os
import re
import sys
import urllib.parse

# The files that count as "working files", relative to the business folder.
ROOT_FILES = ["AGENTS.md", "facts.md", "tasks.md", "rules.md", "lessons.md",
              "approvals.md", "checklist.md"]
FOLDER_PATTERNS = ["plans/*.md", "handoff/*.md"]
# Living files that a copied fact is looked for in (see check_duplicates).
LIVING_FILES = ["tasks.md", "rules.md", "lessons.md", "checklist.md"]

MIN_FACT_LENGTH = 12        # shorter fact values are too generic to compare
WAITING_DAYS = 14           # a waiting item older than this is flagged
STALE_DAYS = 183            # a fact older than this (about 6 months) is flagged

PLACEHOLDER = re.compile(r"\{[^{}\n]*\}")
DATE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
LINK = re.compile(r"\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+[^)]*)?\)")


def parse_date(text):
    """Return a date from 'YYYY-MM-DD', or None if it is not a real date."""
    try:
        return datetime.datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return None


def list_working_files(folder):
    """Return the working files that exist, as paths relative to the folder."""
    found = [name for name in ROOT_FILES if os.path.exists(os.path.join(folder, name))]
    for pattern in FOLDER_PATTERNS:
        matches = glob.glob(os.path.join(glob.escape(folder), pattern))
        found += sorted(os.path.relpath(m, folder) for m in matches)
    return found


def read_lines(folder, name, findings):
    """Read a file as UTF-8 lines (CRLF is fine). On failure, record a finding."""
    path = os.path.join(folder, name)
    try:
        with open(path, "r", encoding="utf-8-sig", newline="") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError) as error:
        findings.append("%s: could not be read (%s)" % (name, type(error).__name__))
        return None
    return text.replace("\r\n", "\n").replace("\r", "\n").split("\n")


def split_row(line):
    """Split a Markdown table row into trimmed cells (an escaped \\| stays in a cell)."""
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    return [cell.strip().replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", body)]


def is_separator(cells):
    """True for the |---|---| line under a table header."""
    return all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c) and any(cells)


def fact_rows(lines):
    """Yield (line_number, cells, header_cells) for each data row of each table."""
    header = None
    in_table = False
    for number, line in enumerate(lines, 1):
        if not line.strip().startswith("|"):
            in_table = False
            header = None
            continue
        cells = split_row(line)
        if not in_table:
            # First row of a table is its header.
            header, in_table = cells, True
            continue
        if is_separator(cells):
            continue
        yield number, cells, header


def check_duplicates(files, contents, findings):
    """Kind 1: a facts.md value copied into another living working file.

    Deliberate exceptions:
    - Only the living files are compared (tasks, rules, lessons, checklist).
      approvals.md must quote the exact approved text, and plans/ and handoff/
      are dated records that keep what was true on their day, so a copy there
      is not a mistake.
    - AGENTS.md may hold the business name, owner and agent names (section 2).
    - The facts.md row named "Name" is skipped: the business name is an
      identifier that every file uses, not a fact that can drift.
    """
    if "facts.md" not in contents:
        return
    others = [n for n in LIVING_FILES if n in contents]
    for number, cells, _header in fact_rows(contents["facts.md"]):
        if len(cells) < 2 or cells[0].strip().lower() == "name":
            continue
        value = cells[1]
        if len(value) < MIN_FACT_LENGTH or "{" in value:
            continue
        for other in others:
            for other_number, line in enumerate(contents[other], 1):
                if value in line:
                    findings.append(
                        "facts.md line %d: the fact \"%s\" is also written out in %s line %d "
                        "(keep it in facts.md and point to it)" % (number, cells[0], other, other_number))
                    break  # one finding per fact per file


def check_tasks(lines, today, findings):
    """Kinds 2 and 3: tasks without an owner, and old waiting items."""
    section = ""
    for number, line in enumerate(lines, 1):
        if line.startswith("#"):
            section = line.lstrip("#").strip().lower()
            continue
        stripped = line.lstrip()
        if re.match(r"- \[[ xX]\]", stripped) and "{" not in stripped:
            match = re.search(r"owner:([^·]*)", stripped)
            if not match or not match.group(1).strip():
                findings.append("tasks.md line %d: this task has no owner" % number)
        if section == "waiting on someone":
            match = re.search(r"since\s+(\d{4}-\d{2}-\d{2})", line)
            since = parse_date(match.group(1)) if match else None
            if since and (today - since).days > WAITING_DAYS:
                findings.append(
                    "tasks.md line %d: waiting since %s, which is %d days ago (limit %d)"
                    % (number, since, (today - since).days, WAITING_DAYS))


def check_stale(lines, today, findings):
    """Kind 4: facts whose Date column is more than 183 days old."""
    for number, cells, header in fact_rows(lines):
        if not header or header[-1].strip().lower() != "date" or len(cells) != len(header):
            continue
        text = cells[-1]
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
            continue
        date = parse_date(text)
        if date and (today - date).days > STALE_DAYS:
            findings.append(
                "facts.md line %d: the fact \"%s\" was last checked %s, %d days ago "
                "(limit %d); check it is still true" % (number, cells[0], text, (today - date).days, STALE_DAYS))


def check_links(folder, name, lines, findings):
    """Kind 5: relative links whose target file or folder does not exist."""
    here = os.path.dirname(os.path.join(folder, name))
    for number, line in enumerate(lines, 1):
        for match in LINK.finditer(line):
            target = match.group(1)
            if "{" in target or target.startswith("#") or target.startswith("/"):
                continue
            if re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", target):  # http:, https:, mailto: ...
                continue
            path = urllib.parse.unquote(target.split("#", 1)[0].split("?", 1)[0])
            if path and not os.path.exists(os.path.join(here, path)):
                findings.append("%s line %d: the link to \"%s\" goes nowhere (no such file or folder)"
                                % (name, number, target))


def main(argv):
    folder = "."
    today = datetime.date.today()
    args = list(argv)
    while args:
        arg = args.pop(0)
        if arg == "--today" and args:
            parsed = parse_date(args.pop(0))
            if parsed:
                today = parsed
        elif arg.startswith("--today="):
            parsed = parse_date(arg.split("=", 1)[1])
            if parsed:
                today = parsed
        else:
            folder = arg

    findings = []
    placeholders = 0
    contents = {}
    files = []
    if not os.path.isdir(folder):
        findings.append("%s: this folder could not be found" % folder)
    else:
        files = list_working_files(folder)
        for name in files:
            lines = read_lines(folder, name, findings)
            if lines is not None:
                contents[name] = lines
                placeholders += sum(len(PLACEHOLDER.findall(line)) for line in lines)

        check_duplicates(files, contents, findings)
        if "tasks.md" in contents:
            check_tasks(contents["tasks.md"], today, findings)
        if "facts.md" in contents:
            check_stale(contents["facts.md"], today, findings)
        for name in files:
            if name in contents:
                check_links(folder, name, contents[name], findings)

    if not findings:
        print("OK")
    else:
        print("1 thing to look at" if len(findings) == 1 else "%d things to look at" % len(findings))
        for finding in findings:
            print(finding)
    print("{placeholders} left to fill: %d" % placeholders)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except Exception as error:  # never fail: report it as a finding instead
        print("1 thing to look at")
        print("health check: stopped by an unexpected problem (%s: %s)" % (type(error).__name__, error))
        print("{placeholders} left to fill: 0")
    sys.exit(0)
