"""Tests for tools/health_check.py.

Run:  python3 -m unittest discover -s tools/tests

Each test copies a folder into a temporary place, plants a problem, and runs the
real command line (python3 tools/health_check.py <folder> --today ...) so the
whole thing is tested the way a person would use it.
"""

import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SCRIPT = os.path.join(REPO, "tools", "health_check.py")
EXAMPLES = os.path.join(REPO, "examples")
BAKERY = "little-ember-bakehouse"

# How each kind of finding looks in the output.
KINDS = {
    "duplicate": "is also written out in",
    "no_owner": "has no owner",
    "waiting": "waiting since",
    "stale": "was last checked",
    "link": "goes nowhere",
}


def run_check(folder, today):
    """Run the real command line. Returns (exit code, output lines)."""
    done = subprocess.run([sys.executable, SCRIPT, folder, "--today", today],
                          capture_output=True, text=True, encoding="utf-8")
    return done.returncode, done.stdout.splitlines()


def counts(lines):
    """Count findings by kind (the lines between the first and last line)."""
    found = {k: 0 for k in KINDS}
    for line in lines[1:-1]:
        for kind, words in KINDS.items():
            if words in line:
                found[kind] += 1
    return found


def as_of(folder):
    """An example's own 'now': the latest YYYY-MM-DD anywhere in its tasks.md."""
    with open(os.path.join(folder, "tasks.md"), encoding="utf-8") as handle:
        return max(re.findall(r"\d{4}-\d{2}-\d{2}", handle.read()))


def append(folder, name, text):
    with open(os.path.join(folder, name), "a", encoding="utf-8") as handle:
        handle.write(text)


def replace(folder, name, old, new):
    path = os.path.join(folder, name)
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    assert text.count(old) == 1, "expected exactly one %r in %s" % (old, name)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text.replace(old, new))


class TempCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def copy_folder(self, source, name="copy"):
        target = os.path.join(self.tmp, name)
        shutil.copytree(source, target)
        return target

    def start_only_folder(self, name="start"):
        """A new folder: only AGENTS.md, facts.md and tasks.md (from the repo root)."""
        target = os.path.join(self.tmp, name)
        os.mkdir(target)
        for file_name in ("AGENTS.md", "facts.md", "tasks.md"):
            shutil.copy(os.path.join(REPO, file_name), target)
        return target


# The five planted problems, each a function that changes a copy of the bakery.
def plant_duplicate(folder, today):
    append(folder, "rules.md", "\n- Reminder: Orders need at least 5 days' notice\n")


def plant_no_owner(folder, today):
    append(folder, "tasks.md", "\n- [ ] T-090 · Tidy the shelf · added 2026-12-01 · due none\n")


def plant_waiting(folder, today):
    old_day = datetime.date.fromisoformat(today) - datetime.timedelta(days=20)
    replace(folder, "tasks.md", "## Waiting on someone\n",
            "## Waiting on someone\n- [ ] T-091 · Reply from the printer · owner: Nell "
            "· waiting on the printer · since %s\n" % old_day)


def plant_stale(folder, today):
    # The Wholesale row is dated 2026-07-01, which is not stale at the as-of date.
    replace(folder, "facts.md", "| Owner | 2026-07-01 |", "| Owner | 2020-01-01 |")


def plant_link(folder, today):
    append(folder, "lessons.md", "\nSee [the old notes](notes/missing-file.md).\n")


PLANTS = {"duplicate": plant_duplicate, "no_owner": plant_no_owner,
          "waiting": plant_waiting, "stale": plant_stale, "link": plant_link}


class PlantedProblems(TempCase):
    def setUp(self):
        super().setUp()
        self.source = os.path.join(EXAMPLES, BAKERY)
        self.today = as_of(self.source)
        _code, lines = run_check(self.source, self.today)
        self.baseline = counts(lines)

    def test_each_kind_is_found_once(self):
        for kind, plant in PLANTS.items():
            with self.subTest(kind=kind):
                folder = self.copy_folder(self.source, "plant_" + kind)
                plant(folder, self.today)
                code, lines = run_check(folder, self.today)
                self.assertEqual(code, 0)
                expected = dict(self.baseline)
                expected[kind] += 1
                self.assertEqual(counts(lines), expected)
                total = sum(expected.values())
                self.assertEqual(lines[0], "%d things to look at" % total)
                self.assertEqual(len(lines), total + 2)

    def test_all_five_together(self):
        folder = self.copy_folder(self.source, "plant_all")
        for plant in PLANTS.values():
            plant(folder, self.today)
        code, lines = run_check(folder, self.today)
        self.assertEqual(code, 0)
        expected = {k: v + 1 for k, v in self.baseline.items()}
        self.assertEqual(counts(lines), expected)
        self.assertEqual(lines[0], "%d things to look at" % sum(expected.values()))

    def test_crlf_line_endings_give_the_same_result(self):
        folder = self.copy_folder(self.source, "crlf")
        for plant in PLANTS.values():
            plant(folder, self.today)
        _code, before = run_check(folder, self.today)
        for root, _dirs, names in os.walk(folder):
            for name in names:
                path = os.path.join(root, name)
                with open(path, "rb") as handle:
                    data = handle.read()
                with open(path, "wb") as handle:
                    handle.write(data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        _code, after = run_check(folder, self.today)
        self.assertEqual(before, after)

    def test_unreadable_file_is_a_finding_and_exit_is_still_zero(self):
        folder = self.copy_folder(self.source, "unreadable")
        with open(os.path.join(folder, "rules.md"), "wb") as handle:
            handle.write(b"\xff\xfe\x00 not valid utf-8 \xc3\x28")
        code, lines = run_check(folder, self.today)
        self.assertEqual(code, 0)
        self.assertTrue(any("rules.md" in line and "could not be read" in line for line in lines))

    def test_missing_folder_is_a_finding_and_exit_is_still_zero(self):
        code, lines = run_check(os.path.join(self.tmp, "nothing-here"), self.today)
        self.assertEqual(code, 0)
        self.assertEqual(lines[0], "1 thing to look at")


class CleanExamples(unittest.TestCase):
    def test_examples_have_no_duplicates_ownerless_tasks_or_broken_links(self):
        for name in sorted(os.listdir(EXAMPLES)):
            folder = os.path.join(EXAMPLES, name)
            if not os.path.isdir(folder):
                continue
            with self.subTest(example=name):
                today = as_of(folder)
                code, lines = run_check(folder, today)
                found = counts(lines)
                # Shown in the test output on purpose (stale and waiting are not asserted).
                print("  %s (as of %s): stale=%d waiting=%d" % (name, today, found["stale"], found["waiting"]))
                self.assertEqual(code, 0)
                self.assertEqual(found["duplicate"], 0)
                self.assertEqual(found["no_owner"], 0)
                self.assertEqual(found["link"], 0)
                self.assertRegex(lines[-1], r"^\{placeholders\} left to fill: \d+$")

    def test_five_examples_exist(self):
        names = [n for n in os.listdir(EXAMPLES) if os.path.isdir(os.path.join(EXAMPLES, n))]
        self.assertEqual(len(names), 5)

    def test_examples_are_clean_on_the_checks_that_do_not_depend_on_the_date(self):
        # Same as above with a fixed date: no finding of the three date-free kinds.
        for name in sorted(os.listdir(EXAMPLES)):
            folder = os.path.join(EXAMPLES, name)
            if os.path.isdir(folder):
                _code, lines = run_check(folder, "2026-12-11")
                found = counts(lines)
                self.assertEqual((found["duplicate"], found["no_owner"], found["link"]), (0, 0, 0), name)


class StartOnlyFolder(TempCase):
    def test_new_folder_has_no_findings_only_the_placeholder_line(self):
        folder = self.start_only_folder()
        code, lines = run_check(folder, "2026-12-11")
        self.assertEqual(code, 0)
        self.assertEqual(lines[0], "OK")
        self.assertEqual(len(lines), 2)
        self.assertRegex(lines[1], r"^\{placeholders\} left to fill: [1-9]\d*$")

    def test_default_folder_and_default_today_work(self):
        folder = self.start_only_folder()
        done = subprocess.run([sys.executable, SCRIPT], cwd=folder, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0)
        self.assertEqual(done.stdout.splitlines()[0], "OK")


class Wording(TempCase):
    def test_ok_one_thing_and_n_things(self):
        folder = self.start_only_folder()
        _c, lines = run_check(folder, "2026-12-11")
        self.assertEqual(lines[0], "OK")

        plant_no_owner(folder, "2026-12-11")
        code, lines = run_check(folder, "2026-12-11")
        self.assertEqual(code, 0)
        self.assertEqual(lines[0], "1 thing to look at")
        self.assertIn("tasks.md line", lines[1])
        self.assertIn("no owner", lines[1])

        append(folder, "tasks.md", "\nSee [gone](gone.md).\n")
        code, lines = run_check(folder, "2026-12-11")
        self.assertEqual(code, 0)
        self.assertEqual(lines[0], "2 things to look at")
        self.assertEqual(len(lines), 4)

    def test_placeholder_line_is_information_not_a_finding(self):
        folder = self.start_only_folder()
        _c, lines = run_check(folder, "2026-12-11")
        self.assertEqual(lines[0], "OK")
        self.assertTrue(lines[-1].startswith("{placeholders} left to fill: "))


if __name__ == "__main__":
    unittest.main()
