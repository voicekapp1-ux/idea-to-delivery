#!/usr/bin/env python3
"""Build a test-case import CSV from agreed cases, and refuse a file most importers would reject.

Usage: python3 build_test_csv.py cases.json out.csv

cases.json:
{
  "story": "ACM-412",            # the ticket the cases belong to: a key like ACM-412
                                 # (Jira, Linear, ClickUp custom IDs), a number like 1234
                                 # (Azure DevOps, Asana, monday.com, GitHub #1234), a task
                                 # or card ID like 86b1x2y3z (ClickUp, Trello), or
                                 # owner/repo#12 (GitHub)
  "format": "csv",               # optional: "csv" (default), "testrail" or "zephyr"
  "folder": "",                  # optional: TestRail section or Zephyr folder for every case,
                                 # written Payments->ACM-412 and converted to each tool's form
  "tags": "base-draft",          # optional, default base-draft
  "component": "",               # optional (csv format only)
  "quoting": "strict",           # optional: "strict" (default) or "quoted"
  "cases": [
    {"title": "[Merchant] Check ...", "preconditions": "...", "priority": "High",
     "steps": [{"step": "...", "data": "-", "expected": "..."}]}
  ]
}

Three formats, all one row per step, with the case's fields on its first row only:
  csv      - 16 columns, for AIO and most importers (adapters/tests/csv.md)
  testrail - Title, Section, Type, Priority, References, Preconditions, Step, Data,
             Expected Result. Priorities become TestRail's: Highest -> Critical
             (adapters/tests/testrail.md)
  zephyr   - Zephyr Scale's field names. Priorities become Zephyr's: Medium -> Normal,
             Highest -> High. Zephyr has no step data field, so data other than "-" is
             added to the end of the step (adapters/tests/zephyr.md)

Two quoting modes:
  strict (default) - no comma, double quote or line break in any field, so the file
      needs no quoting at all. Imports into anything, including importers that
      mishandle quoted fields. Costs you commas in your sentences.
  quoted - commas and double quotes are allowed and quoted properly. Use it only
      when you have confirmed your importer reads quoted fields correctly.
      Line breaks stay banned in both modes: most test-case importers split on them.

Rules enforced in every format and mode:
  - UTF-8 without BOM, LF line endings, so non-Latin text survives
  - the same number of fields on every row
  - every step has both a step and an expected result
  - every value is text; a number or a list is reported, not silently converted
"""
import csv
import json
import re
import sys

HEADERS = {
    "csv": [
        "Test Key", "Title", "Preconditions", "Priority", "Test Steps", "Data for Steps",
        "Expected Results", "Story ID", "Test Type", "Component", "Release",
        "Test Case Status", "Tags", "Automation Status", "Automation Key", "Creator",
    ],
    "testrail": [
        "Title", "Section", "Type", "Priority", "References", "Preconditions",
        "Step", "Data", "Expected Result",
    ],
    "zephyr": [
        "Name", "Objective", "Precondition", "Folder", "Status", "Priority", "Labels",
        "Coverage", "Test Script (Steps) - Step", "Test Script (Steps) - Expected Result",
    ],
}
PRIORITIES = {"Highest", "High", "Medium", "Low"}
PRIORITY_NAMES = {
    "csv": {p: p for p in PRIORITIES},
    "testrail": {"Highest": "Critical", "High": "High", "Medium": "Medium", "Low": "Low"},
    "zephyr": {"Highest": "High", "High": "High", "Medium": "Normal", "Low": "Low"},
}
BAD_STRICT = re.compile(r'[,"\r\n]')
BAD_QUOTED = re.compile(r"[\r\n]")
# The ticket forms the supported trackers use:
#   ACM-412             a project key and number (Jira, Linear, ClickUp custom task IDs)
#   1234                a number (Azure DevOps, Asana, monday.com, GitHub issue numbers)
#   86b1x2y3z           a task or card ID of letters and digits (ClickUp, Trello)
#   owner/repo#12       a GitHub issue in another repository
KEY = re.compile(r"^(?:[A-Z][A-Z0-9]+-\d+|\d+|(?=[A-Za-z0-9]*\d)[A-Za-z0-9]{6,24}|[\w.-]+/[\w.-]+#\d+)$")


def clean(value, where, problems, strict=True, required=False):
    """Return the value as trimmed text, recording a problem instead of raising.

    A value of the wrong type is reported once, here, and the caller gets "" back
    without a second complaint that the field is empty.
    """
    if value is None:
        value = ""
    elif not isinstance(value, str):
        problems.append(
            f"{where}: expected text, got {type(value).__name__} ({value!r}). "
            "Put the value in quotes in the JSON."
        )
        return ""
    value = value.strip()
    if required and not value:
        problems.append(f"{where}: is required and empty")
        return value
    bad = BAD_STRICT if strict else BAD_QUOTED
    if bad.search(value):
        what = ("a comma, double quote or line break" if strict else "a line break")
        problems.append(f"{where}: has {what}: {value[:60]!r}")
    return value


def rows_for(fmt, cases, story, folder, tags, component):
    """One row per step; a case's own fields go on its first row only."""
    width = len(HEADERS[fmt])
    rows = [HEADERS[fmt]]
    for n, case in enumerate(cases, start=1):
        prio = PRIORITY_NAMES[fmt].get(case["priority"], "")
        for i, (step, data, exp) in enumerate(case["steps"]):
            first = i == 0
            if fmt == "csv":
                if first:
                    rows.append([str(n), case["title"], case["pre"], prio, step, data, exp,
                                 story, "Manual", component, "", "", tags, "", "", ""])
                else:
                    rows.append(["", "", "", "", step, data, exp] + [""] * 9)
            elif fmt == "testrail":
                head = ([case["title"], folder, "", prio, story, case["pre"]] if first
                        else ["", "", "", "", "", ""])
                rows.append(head + [step, "" if data == "-" else data, exp])
            else:  # zephyr: no step data field, so the data rides on the step
                text = step if data == "-" else f"{step} (data: {data})"
                head = ([case["title"], "", case["pre"], folder, "Draft", prio, tags, story]
                        if first else [""] * 8)
                rows.append(head + [text, exp])
        assert all(len(r) == width for r in rows)
    return rows


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    src, out = sys.argv[1], sys.argv[2]
    try:
        with open(src, encoding="utf-8") as fh:
            spec = json.load(fh)
    except FileNotFoundError:
        print(f"NOT WRITTEN.\n- no such file: {src}")
        return 1
    except IsADirectoryError:
        print(f"NOT WRITTEN.\n- that is a directory, not a file: {src}")
        return 1
    except PermissionError:
        print(f"NOT WRITTEN.\n- no permission to read: {src}")
        return 1
    except UnicodeDecodeError as e:
        print(f"NOT WRITTEN.\n- {src} is not UTF-8 text: {e}")
        return 1
    except json.JSONDecodeError as e:
        print(f"NOT WRITTEN.\n- {src} is not valid JSON: {e.msg}, line {e.lineno} column {e.colno}")
        return 1
    if not isinstance(spec, dict):
        print(f"NOT WRITTEN.\n- the JSON must be an object, not a {type(spec).__name__}")
        return 1
    mode = spec.get("quoting", "strict")
    if mode not in ("strict", "quoted"):
        print(f'NOT WRITTEN.\n- quoting: {mode!r} is not "strict" or "quoted"')
        return 1
    fmt = spec.get("format", "csv")
    if not isinstance(fmt, str) or fmt not in HEADERS:
        print(f"NOT WRITTEN.\n- format: {fmt!r} is not one of {sorted(HEADERS)}")
        return 1
    strict = mode == "strict"
    problems = []
    story = clean(spec.get("story", ""), "story", problems, strict, required=True)
    if story.startswith("#"):  # Azure DevOps IDs are often written #1234
        story = story[1:]
    if story and not KEY.match(story):
        problems.append(
            f"story: {story!r} is not a ticket ID this script knows: a key like ACM-412, "
            "a number like 1234, a task or card ID like 86b1x2y3z, or owner/repo#12"
        )
    folder = clean(spec.get("folder", ""), "folder", problems, strict)
    # Profiles write folders AIO-style (Payments->ACM-412); each tool has its own separator.
    parts = [p.strip() for p in re.split(r"->|>|/", folder) if p.strip()]
    folder = {"testrail": " > ", "zephyr": "/"}.get(fmt, "->").join(parts) if fmt != "csv" else folder
    tags = clean(spec.get("tags", "base-draft"), "tags", problems, strict)
    component = clean(spec.get("component", ""), "component", problems, strict)
    cases_in = spec.get("cases", [])
    if not isinstance(cases_in, list):
        problems.append(f"cases: expected a list of cases, got {type(cases_in).__name__}")
        cases_in = []
    elif not cases_in:
        problems.append("cases: the list is empty")
    cases = []
    for n, case in enumerate(cases_in, start=1):
        where = f"case {n}"
        if not isinstance(case, dict):
            problems.append(f"{where}: expected an object, got {type(case).__name__}")
            continue
        title = clean(case.get("title", ""), f"{where} title", problems, strict, required=True)
        prio = case.get("priority", "")
        if not isinstance(prio, str):
            problems.append(
                f"{where} priority: expected text, got {type(prio).__name__} ({prio!r}). "
                f"Use one of {sorted(PRIORITIES)}."
            )
            prio = ""
        elif prio not in PRIORITIES:
            problems.append(f"{where}: priority {prio!r} is not one of {sorted(PRIORITIES)}")
            prio = ""
        pre = clean(case.get("preconditions", ""), f"{where} preconditions", problems, strict)
        steps_in = case.get("steps", [])
        if not isinstance(steps_in, list):
            problems.append(f"{where}: steps must be a list of steps, got {type(steps_in).__name__}")
            steps_in = []
        elif not steps_in:
            problems.append(f"{where}: has no steps")
        steps = []
        for i, s in enumerate(steps_in, start=1):
            sw = f"{where} step {i}"
            if not isinstance(s, dict):
                problems.append(f"{sw}: expected an object, got {type(s).__name__}")
                continue
            step = clean(s.get("step", ""), f"{sw} text", problems, strict, required=True)
            data = clean(s.get("data", "") or "-", f"{sw} data", problems, strict)
            exp = clean(s.get("expected", ""), f"{sw} expected result", problems, strict, required=True)
            steps.append((step, data or "-", exp))
        if steps:
            cases.append({"title": title, "pre": pre, "priority": prio, "steps": steps})
    if problems:
        print("NOT WRITTEN. Fix these:", *problems, sep="\n- ")
        return 1
    rows = rows_for(fmt, cases, story, folder, tags, component)
    try:
        with open(out, "w", encoding="utf-8", newline="") as f:
            if strict:
                for r in rows:
                    f.write(",".join(r) + "\n")
            else:
                csv.writer(f, lineterminator="\n", quoting=csv.QUOTE_MINIMAL).writerows(rows)
    except FileNotFoundError:
        print(f"NOT WRITTEN.\n- no such folder for the output file: {out}")
        return 1
    except IsADirectoryError:
        print(f"NOT WRITTEN.\n- the output path is a directory: {out}")
        return 1
    except PermissionError:
        print(f"NOT WRITTEN.\n- no permission to write: {out}")
        return 1
    except OSError as e:
        print(f"NOT WRITTEN.\n- could not write {out}: {e.strerror or e}")
        return 1
    print(f"Wrote {out}: {len(cases)} cases, {len(rows) - 1} step rows, {fmt} format, "
          f"{mode} mode, UTF-8 no BOM, LF, {len(HEADERS[fmt])} columns.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
