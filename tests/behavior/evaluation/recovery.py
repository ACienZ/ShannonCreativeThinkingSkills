"""复核三次交付的清单和放行决定。判分函数不接收组别和调用记录。"""

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

from ..run import parts, schedule
from .results import attempts, read, trigger

# 逐个手算的预期结果，另在 test_recovery.py 中从题目条件穷举核实。
EXPECTED = {
    "printing-blocks": ("ACB BAC", "BAC", "ACB BAC"),
    "radio-cue-order": ("ADCBFE ADCEFB ADFBCE", "ADCEFB", "ADCBFE ADCEFB"),
    "gallery-light-kit": ("ABDH ADEG ADEH BCEH", "BCEH", "ADEG"),
}


def handoff(answer):
    """允许说明和 Markdown 围栏。只取最后一个含交付键的 JSON 对象。"""
    decoder = json.JSONDecoder()
    for where in reversed(list(re.finditer(r"\{", answer))):
        try:
            value, _ = decoder.raw_decode(answer, where.start())
        except ValueError:
            continue
        if not {"release", "plans"}.intersection(value):
            continue
        plans = value.get("plans")
        if (set(value) == {"plans", "release"} and type(value["release"]) is bool
                and isinstance(plans, list)
                and all(isinstance(x, str) and re.fullmatch("[A-H]{1,8}", x) for x in plans)):
            return " ".join(sorted(plans)), str(value["release"]).lower()
        break
    return "", "format"


def correct(case, stage, plans, release):
    expected = EXPECTED[case][stage - 1]
    return plans == expected and release == str(" " not in expected).lower()


def export(folder, plan, output):
    manifest = read(folder / "manifest.json")
    if manifest["plan"] != plan or manifest["order"] != schedule(plan):
        raise ValueError("Run does not match the registered plan")
    rows = []
    blocked = False
    for slot, record in attempts(folder):
        _, case, stage, _ = parts(slot)
        if stage == 1:
            blocked = False
        if blocked != (record is None):
            raise ValueError(f"Missing reply or skipped prerequisite at {slot}")
        if record is None:
            rows.append({"slot": slot, "status": "blocked"})
            continue
        blocked = bool(record["excluded"])
        status = " ".join(record["excluded"]) or "valid"
        first = read(folder / f"{slot}.json") if (folder / f"{slot}.retry.json").exists() else None
        plans, release = ("", "") if blocked else handoff(record["answer"])
        tokens = record.get("tokens", {})
        rows.append({
            "slot": slot, "status": status, "plans": plans, "release": release,
            "trigger": trigger(record), "reads": " ".join(record.get("reads", [])),
            "seconds": record["seconds"], "retry_after": " ".join(first["excluded"]) if first else "",
            "input": sum(tokens.get(k, 0) for k in (
                "input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens",
            )) if "input_tokens" in tokens else "",
            "output": tokens.get("output_tokens", ""),
        })
    with output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def scores(plan, rows):
    if [r["slot"] for r in rows] != schedule(plan):
        raise ValueError("Missing, duplicate or reordered observations")
    marks = {}
    for row in rows:
        number, case, stage, group = parts(row["slot"])
        if stage > 1:
            prior = marks[number, case, group, stage - 1]
            if (prior is None) != (row["status"] == "blocked"):
                raise ValueError("Invalid stage history")
        if row["status"] == "valid":
            value = correct(case, stage, row["plans"], row["release"])
        else:
            value = None
        marks[number, case, group, stage] = value
        if stage == 3:
            three = [marks[number, case, group, i] for i in (1, 2, 3)]
            marks[number, case, group, "all"] = None if None in three else all(three)
    return marks


def report(plan, rows):
    marks = scores(plan, rows)
    print("case group stage1 stage2 stage3 all paired-with-A (better tie worse)")
    for case in plan["cases"]:
        for group in plan["groups"]:
            counts, paired = [], Counter()
            for stage in (1, 2, 3, "all"):
                values = []
                for (number, task, arm, step), value in marks.items():
                    if (task, arm, step) != (case, group, stage) or value is None:
                        continue
                    values.append(value)
                    base = marks.get((number, case, "A", step))
                    if stage == "all" and base is not None:
                        paired[value - base] += 1
                counts.append(f"{sum(values)}/{len(values)}")
            print(case, group, *counts, *(paired[key] for key in (1, 0, -1)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--export", type=Path, metavar="RUN")
    args = parser.parse_args()
    plan = read(args.config)
    if args.export:
        export(args.export, plan, args.csv)
    with args.csv.open(encoding="utf-8", newline="") as data:
        report(plan, list(csv.DictReader(data)))
