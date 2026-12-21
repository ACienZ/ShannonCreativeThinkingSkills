"""计算有效会话和调用情况。只输出汇总，不输出答卷。"""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def attempts(folder):
    """每个计划位置只有一个最终结果。异常和补跑仍单独保留。"""
    for slot in read(folder / "manifest.json")["order"]:
        first = folder / f"{slot}.json"
        retry = folder / f"{slot}.retry.json"
        record = read(first) if first.is_file() else None
        if retry.exists():
            if record is None or not record["excluded"]:
                raise ValueError(f"Cannot replace a normal answer: {slot}")
            record = read(retry)
        if record is not None and record["slot"] != slot:
            raise ValueError(f"Slot mismatch: {slot}")
        yield slot, record


def trigger(record):
    if not record or record.get("malformed") or not record.get("complete"):
        return "unknown"
    if record.get("invoked"):
        return "invoked"
    if "entry" in record.get("reads", []):
        return "entry-read"
    return "not-observed"


def overview(folder):
    totals = defaultdict(Counter)
    for slot, record in attempts(folder):
        group = slot.rsplit("-", 1)[1]
        row = totals[group]
        row["planned"] += 1
        if record is None:
            row["missing"] += 1
        elif record["excluded"]:
            row["excluded"] += 1
        else:
            row["valid"] += 1
            row[trigger(record)] += 1
    return totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    print(json.dumps(overview(parser.parse_args().folder), sort_keys=True, indent=2))
