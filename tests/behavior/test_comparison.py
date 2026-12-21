import csv
import json

import pytest

from .evaluation.blind import make_packets
from .evaluation.comparison import EXPLORATION, GROUPS, ROUTINE, check, export, report


def test_export_drops_answers_and_permissions(tmp_path):
    slot = "01-python-version-E"
    (tmp_path / "manifest.json").write_text(json.dumps({"order": [slot]}))
    record = {
        "answer": "PRIVATE Claude shannon-thinking", "events": [], "runs": [],
        "excluded": [], "complete": True, "invoked": True, "slot": slot, "seconds": 5.1,
        "tokens": {"input_tokens": 2, "cache_read_input_tokens": 10, "output_tokens": 5},
    }
    (tmp_path / f"{slot}.json").write_text(json.dumps(record))
    make_packets(tmp_path)
    packet = (tmp_path / "review/answer-0001.json").read_text()
    assert "Claude" not in packet and "shannon-thinking" not in packet and slot not in packet
    votes = tmp_path / "grades.json"
    votes.write_text(json.dumps({"answer-0001": "fail"}))
    result = tmp_path / "results.csv"
    export(tmp_path, votes, result)
    assert "PRIVATE" not in result.read_text()
    row = next(csv.DictReader(result.read_text().splitlines()))
    assert (row["result"], row["trigger"], row["input"]) == ("fail", "invoked", "12")


def test_measured_differences_use_matched_rounds(capsys):
    rows = [
        {"round": str(n), "group": g, "case": task, "result": "pass",
         "trigger": "not-observed", "seconds": "5", "input": "", "output": ""}
        for task in ROUTINE + EXPLORATION for n in range(1, 6) for g in GROUPS
    ]
    with pytest.raises(ValueError):
        check(rows[:-1] + [rows[0]])
    # 只有第一道工具题在 A 组失败。六题等权差 1/6，合并同工具的两题后差 1/10。
    for row in rows:
        if row["case"] == EXPLORATION[0] and row["group"] == "A":
            row["result"] = "fail"
    report(rows)
    output = capsys.readouterr().out
    assert "equal tasks (pp) 16.67" in output and "equal sources (pp) 10.0" in output
    assert "1 1 5 0" in output
    for row in rows:
        if row["case"] == EXPLORATION[0] and row["group"] == "D":
            row["result"] = "excluded"
    report(rows)
    output = capsys.readouterr().out
    assert "equal tasks" not in output and "1 0 5 0" in output
