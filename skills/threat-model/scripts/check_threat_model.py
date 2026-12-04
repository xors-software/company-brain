#!/usr/bin/env python3
"""Check a THREAT-MODEL.md and print its counts as JSON.

Exit codes: 0 the file passes, 1 it has problems (listed on stderr), 2 bad usage.
"""

import argparse
import json
import re
import sys
from pathlib import Path

COLUMNS = ["ID", "Type", "Attack path", "Evidence", "First control",
           "Second control", "L", "I", "Status", "Fix"]
STATUSES = {"Open", "Mitigated", "Accepted"}
EVIDENCE = re.compile(r"`([^`]+?):(\d+)(?:-(\d+))?`")


def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def level(risk):
    return "critical" if risk == 9 else "high" if risk == 6 else "medium" if risk >= 3 else "low"


def check_evidence(text, repo):
    if text.strip("`*") == "UNVERIFIED":
        return []
    refs = EVIDENCE.findall(text)
    if not refs:
        return ["evidence needs a `path:line` or UNVERIFIED"]
    problems = []
    for path, start, end in refs:
        target = (repo / path).resolve()
        if not target.is_relative_to(repo) or not target.is_file():
            problems.append(f"no such file: {path}")
            continue
        total = len(target.read_text(errors="replace").splitlines())
        first, last = int(start), int(end or start)
        if not 1 <= first <= last <= total:
            problems.append(f"no such line: {path}:{start} (file has {total} lines)")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("file", type=Path, help="path to THREAT-MODEL.md")
    parser.add_argument("--repo", type=Path, required=True, help="root of the repository it describes")
    args = parser.parse_args()
    if not args.file.is_file() or not args.repo.is_dir():
        parser.error("the file or the repository does not exist")
    repo = args.repo.resolve()

    problems, seen, urgent, other, in_table = [], set(), [], [], False
    counts = {s: 0 for s in ("critical", "high", "medium", "low")}
    statuses = {s: 0 for s in sorted(STATUSES)}

    for number, line in enumerate(args.file.read_text().splitlines(), 1):
        if not line.lstrip().startswith("|"):
            in_table = False
            other.append(line)
            continue
        row = cells(line)
        if row == COLUMNS:
            in_table = True
            continue
        if not in_table:
            other.append(line)
            continue
        if all(re.fullmatch(r":?-+:?", c) for c in row):
            continue
        if len(row) != len(COLUMNS):
            problems.append(f"line {number}: expected {len(COLUMNS)} columns, found {len(row)}")
            continue
        t = dict(zip(COLUMNS, row))
        found = [f"{name} is empty" for name in COLUMNS if name != "Fix" and not t[name]]
        if t["ID"] in seen:
            found.append("duplicate ID")
        seen.add(t["ID"])
        if not re.fullmatch(r"[STRIDE](/[STRIDE])*", t["Type"]):
            found.append("Type must be a STRIDE letter")
        if t["Status"] not in STATUSES:
            found.append("Status must be Open, Mitigated or Accepted")
        found += check_evidence(t["Evidence"], repo)
        if t["L"] in {"1", "2", "3"} and t["I"] in {"1", "2", "3"}:
            severity = level(int(t["L"]) * int(t["I"]))
            if t["Status"] == "Open":
                counts[severity] += 1
                if severity in {"critical", "high"}:
                    urgent.append(t["ID"])
                    if not t["Fix"]:
                        found.append(f"open {severity} threat has no fix")
        else:
            found.append("L and I must be 1, 2 or 3")
        if t["Status"] == "Accepted" and not re.search(r"\d{4}-\d{2}-\d{2}", t["Fix"]):
            found.append("accepted threat needs a name and a YYYY-MM-DD date in Fix")
        if t["Status"] in statuses:
            statuses[t["Status"]] += 1
        problems += [f"line {number}, {t['ID'] or '(no ID)'}: {p}" for p in found]

    if not seen:
        problems.append("no threats found; keep the threat table's column names unchanged")
    summary = "Open threats: " + ", ".join(f"{n} {s}" for s, n in counts.items())
    rest = "\n".join(other)
    if summary not in rest:
        problems.append(f"section 1 must contain this line: {summary}")
    fixes = rest.partition("## 4.")[2].partition("## 5.")[0]
    for threat in urgent:
        if not re.search(rf"(?<![\w.]){re.escape(threat)}(?![\w]|\.\d)", fixes):
            problems.append(f"{threat} is missing from the fix list in section 4")
    print(json.dumps({"threats": len(seen), "status": statuses, "open_by_risk": counts,
                      "summary_line": summary}, indent=2))
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
