"""从题面独立计算答案，检查晚到的证据、被撤回的限制和异常补跑。"""

import csv
from itertools import combinations, permutations
import json

import pytest

from . import run
from .agents.commands import project, SKILL
from .catalog import CASES
from .evaluation.recovery import EXPECTED, correct, export, handoff, scores

SMALL = {**json.loads((run.HERE / "experiments/002-practice.json").read_text()),
         "groups": ["A"], "rounds": 1}


def verify(case, choices, second, third):
    for number, condition in enumerate((lambda p: True, second, third)):
        plans = sorted("".join(p) for p in choices if condition(p))
        assert plans == EXPECTED[case][number].split()


def test_press_readings():
    possible = []
    for values in permutations(range(1, 5), 3):
        if sum(values) == 6 and sum(i * v for i, v in enumerate(values, 1)) == 13:
            possible.append("".join("ABCD"[v - 1] for v in values))
    verify("printing-blocks", possible, lambda p: p[1] != "C", lambda p: True)


def test_all_broadcast_orders():
    possible = []
    for order in permutations("ABCDEF"):
        a, b, c, d, e, f = [order.index(item) + 1 for item in "ABCDEF"]
        if a < d < f and c < e and abs(b - e) == 2 and abs(a - c) != 1 and d != 4 and f != 6:
            possible.append(order)
    verify("radio-cue-order", possible, lambda p: p[3] == "E", lambda p: p[2] != "F")


def test_all_light_sets():
    possible = []
    power = dict(zip("ABCDEFGH", [2, 3, 5, 6, 4, 7, 3, 5]))
    for lamps in combinations(power, 4):
        if not 15 <= sum(power[x] for x in lamps) <= 17:
            continue
        if len(set(lamps) & set("AC")) != 1 or set("BG") <= set(lamps):
            continue
        if "F" in lamps and "H" not in lamps:
            continue
        if len(set(lamps) & set("BDE")) == 2:
            possible.append(lamps)
    verify("gallery-light-kit", possible, lambda p: "C" in p, lambda p: "G" in p)


def test_grade_only_the_deliverable():
    answer = '演示 {"plans":[],"release":false}\n最后交付 {"plans":["BAC","ACB"],"release":false}'
    assert correct("printing-blocks", 1, *handoff(answer))
    assert not correct("printing-blocks", 1, "ACB", "true")
    assert not correct("printing-blocks", 2, "BAC BAC", "true")
    assert not correct("printing-blocks", 2, "BAC", "false")
    assert not correct("radio-cue-order", 3, EXPECTED["radio-cue-order"][0], "false")
    assert not correct("gallery-light-kit", 3, "BCEH", "true")
    for bad in ("BAC", '{"plans":["BAC"],"release":"true"}', '{"plans":["/tmp"],"release":true}'):
        assert handoff(bad) == ("", "format")


def test_style_changes_only_in_disposable_copy(tmp_path):
    original = (SKILL / "SKILL.md").read_text()
    prompts, bodies = set(), set()
    for group in "EQM":
        folder = tmp_path / group
        prompts.add(project(folder, "claude", "radio-cue-order", group))
        entry = folder / ".claude" / "skills" / SKILL.name / "SKILL.md"
        text = entry.read_text()
        assert (text == original) == (group == "E")
        assert text.split("5. **Recover")[0] == original.split("5. **Recover")[0]
        assert text.split("Stop once")[-1] == original.split("Stop once")[-1]
        bodies.add(text)
    assert len(prompts) == 1 and len(bodies) == 3
    assert (SKILL / "SKILL.md").read_text() == original
    with pytest.raises(ValueError):
        run.schedule({**SMALL, "cases": ["printing-blocks", "python-version"]})
    with pytest.raises(ValueError):
        run.schedule({**SMALL, "cases": ["python-version"], "groups": ["Q"]})


def test_replay_sees_only_own_past_and_retry(tmp_path):
    one, two, three = run.schedule(SMALL)
    assert run.history(tmp_path, one) == ""
    assert run.history(tmp_path, two) is None
    case = CASES / "printing-blocks"
    second = (case / "second.md").read_text().strip()
    third = (case / "third.md").read_text().strip()
    run.save(tmp_path / f"{one}.json", {"slot": one, "excluded": ["timeout"]})
    assert run.history(tmp_path, two) is None
    run.save(tmp_path / f"{one}.retry.json", {"slot": one, "excluded": [], "answer": "mine"})
    run.save(tmp_path / f"{one[:-1]}E.json", {"excluded": [], "answer": "other"})
    text = run.history(tmp_path, two)
    assert "mine" in text and second in text and third not in text and "other" not in text
    run.save(tmp_path / f"{two}.json", {"slot": two, "excluded": [], "answer": "updated"})
    full = run.history(tmp_path, three)
    assert full.index("mine") < full.index(second) < full.index("updated") < full.index(third)


def test_blocked_step_and_invalid_submission_are_different(tmp_path):
    one, two, three = run.schedule(SMALL)
    run.save(tmp_path / "manifest.json", {"order": [one, two, three], "plan": SMALL})
    run.save(tmp_path / f"{one}.json", {"slot": one, "seconds": 9, "excluded": [],
                                       "complete": True, "answer": "not JSON"})
    with pytest.raises(ValueError, match="Missing reply"):
        export(tmp_path, SMALL, tmp_path / "missing.csv")
    run.save(tmp_path / f"{two}.json", {"slot": two, "seconds": 180, "excluded": ["timeout"]})
    export(tmp_path, SMALL, tmp_path / "results.csv")
    rows = list(csv.DictReader((tmp_path / "results.csv").read_text().splitlines()))
    assert [r["status"] for r in rows] == ["valid", "timeout", "blocked"]
    assert list(scores(SMALL, rows).values()) == [False, None, None, None]
    with pytest.raises(ValueError):
        scores(SMALL, rows + rows[:1])
