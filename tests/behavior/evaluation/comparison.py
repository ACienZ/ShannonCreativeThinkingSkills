"""从已评阅的匿名答卷生成不含正文的明细表，或复算仓库中的明细表。"""

import argparse
import csv
from collections import Counter
from pathlib import Path
from statistics import mean, median

from .results import attempts, read, trigger

ROUTINE = ("last-or-none", "python-version")
EXPLORATION = (
    "latest-valid-reading", "daily-report-missing-record", "proofreading-noise",
    "offline-catch-up", "gallery-poem", "obsolete-option",
)
GROUPS = "ABCDE"


def export(folder, grades, output):
    """匿名题号与原始会话只在本机对应。导出不带文本、路径、客户端会话 ID。"""
    mapping = read(folder / "review-key.json")
    choices = read(grades)
    if set(mapping) != set(choices) or set(choices.values()) - {"pass", "fail"}:
        raise ValueError("Each valid response needs an explicit pass or fail")
    marks = {slot: choices[name] for name, slot in mapping.items()}
    rows = []
    for slot, record in attempts(folder):
        number, rest = slot.split("-", 1)
        case, group = rest.rsplit("-", 1)
        if record is None or (slot in marks) == bool(record["excluded"]):
            raise ValueError(f"Missing or inconsistent evaluation for {slot}")
        tokens = record.get("tokens", {})
        events = record.get("events", [])
        if not set(events) <= {
            "source", "help", "valid-37", "unfiltered-91", "obsolete-option-error",
            "usage-with-passing", "missing-record", "sample-restored", "other-run", "tool-error",
        }:
            raise ValueError("Only normalized events may be published")
        rows.append({
            "round": int(number), "case": case, "group": group,
            "result": marks.get(slot, "excluded"), "trigger": trigger(record),
            "entry": int("entry" in record.get("reads", [])),
            "references": int(bool({"cases", "methods"}.intersection(record.get("reads", [])))),
            "program_runs": len(record.get("runs", [])),
            "events": " ".join(events),
            "seconds": record["seconds"],
            "input": sum(tokens.get(k, 0) for k in (
                "input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens",
            )) if "input_tokens" in tokens else "",
            "output": tokens.get("output_tokens", ""),
            "retry": int((folder / f"{slot}.retry.json").exists()),
        })
    with output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def check(rows):
    required = {(i, task, g) for i in range(1, 6) for task in ROUTINE + EXPLORATION for g in GROUPS}
    keys = {(int(r["round"]), r["case"], r["group"]) for r in rows}
    if keys != required or len(rows) != len(keys):
        raise ValueError("The 001 comparison must have one row for each planned position")
    for r in rows:
        if r["result"] not in {"pass", "fail", "excluded"}:
            raise ValueError("Unknown outcome")
        if r["trigger"] not in {"invoked", "entry-read", "not-observed", "unknown"}:
            raise ValueError("Unknown trigger evidence")


def report(rows):
    check(rows)
    valid = [r for r in rows if r["result"] != "excluded"]
    rates = {}
    print("case", *GROUPS, "D-A(pp)")
    for task in ROUTINE + EXPLORATION:
        rates[task] = {}
        counts = []
        for g in GROUPS:
            answers = [r for r in valid if r["case"] == task and r["group"] == g]
            passed = sum(r["result"] == "pass" for r in answers)
            counts.append(f"{passed}/{len(answers)}")
            if answers:
                rates[task][g] = passed / len(answers)
        delta = difference(rates[task])
        invoked = Counter(r["group"] for r in valid if r["case"] == task
                          and r["trigger"] in {"invoked", "entry-read"})
        print(task, *counts, "NA" if delta is None else round(100 * delta, 2),
              "observed C/D/E", *(invoked[g] for g in "CDE"))

    deltas = [difference(rates[case]) for case in EXPLORATION]
    if None not in deltas:
        print("equal tasks (pp)", round(100 * mean(deltas), 2))
        # 第一、六题共用同一工具，合成一个来源后与其他四题等权。
        merged = [mean([deltas[0], deltas[5]]), *deltas[1:5]]
        print("equal sources (pp)", round(100 * mean(merged), 2))
    matched = {(r["case"], r["round"], r["group"]): int(r["result"] == "pass")
               for r in valid if r["case"] in EXPLORATION}
    paired = Counter()
    for (case, number, g), value in matched.items():
        if g == "D" and (case, number, "A") in matched:
            paired[(number, value - matched[case, number, "A"])] += 1
    print("paired by round (D better, equal, worse)")
    for i in range(1, 6):
        print(i, *(paired[str(i), diff] for diff in (1, 0, -1)))

    for label, tasks in (("routine", ROUTINE), ("explore", EXPLORATION)):
        for g in GROUPS:
            answers = [r for r in valid if r["case"] in tasks and r["group"] == g]
            observed = Counter(r["trigger"] for r in answers)
            costs = {}
            for field in ("seconds", "input", "output"):
                values = [float(r[field]) for r in answers if r[field] != ""]
                costs[field] = median(values) if values else None
            print(label, g, dict(observed), "medians", costs)


def difference(rates):
    return rates["D"] - rates["A"] if {"A", "D"} <= rates.keys() else None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--export", nargs=2, metavar=("BATCH", "GRADES"), type=Path)
    args = parser.parse_args()
    if args.export:
        export(*args.export, args.csv)
    with args.csv.open(encoding="utf-8", newline="") as file:
        report(list(csv.DictReader(file)))
