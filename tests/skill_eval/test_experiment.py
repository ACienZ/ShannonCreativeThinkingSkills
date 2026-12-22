"""通过真实流程和可控的会话替身验证筛选、匿名、复核与中断处理。"""

import json
import re

import pytest

from tests.skill_eval.experiment import evaluate
from tests.skill_eval.grading import grades
from tests.skill_eval.plan import CONFIG, HERE, order, prepare
from tests.skill_eval.report import report


@pytest.fixture
def plan():
    data = prepare(HERE / "examples/print-queue.md", HERE / "examples/print-queue.criteria.md", CONFIG)
    data["config"]["rounds"] = 2
    data["order"] = order(data["config"])
    return data


class Sessions:
    """对每份答卷只按内容评分。用编号核对作答身份和顺序是否泄漏。"""

    def __init__(self, screen, base="failed", skill="good", used=True):
        self.screen = iter(screen)
        self.grade = {"base": base, "skill": skill}
        self.used = used
        self.calls = []
        self.marks = {}
        self.presented = {}

    def __call__(self, cfg, slot, role, prompt):
        self.calls.append((slot, role))
        if role != "judge":
            assert "5040" not in prompt and "71" not in prompt
            answer = f"结果 {len(self.calls)}。shannon-thinking"
            grade = next(self.screen) if slot.startswith("screen") else self.grade[role]
            self.marks[answer.split("。")[0]] = grade
        else:
            data = json.loads(prompt.split("\n\n")[-1])
            assert "5040" in data["参考资料"]
            assert all(word not in prompt for word in (
                "shannon-thinking", "pair-", "screen-", "claude-sonnet", "explicit"))
            self.presented[slot] = list(data["答卷"].values())
            reply = {}
            for label, value in data["答卷"].items():
                quote = value.split("。")[0]
                reply[label] = {"grade": self.marks[quote], "quote": quote, "reason": "核对总罚金"}
            answer = json.dumps(reply, ensure_ascii=False)
        return {"slot": slot, "answer": answer, "complete": True, "excluded": [], "seconds": 1,
                "invoked": role == "skill" and self.used}


@pytest.mark.parametrize("marks,state", [
    (["good", "good"], "easy"),
    (["failed", "good", "good"], "easy"),
    (["good", "unknown"], "unknown"),
    (["unknown"], "unknown"),
])
def test_stop_before_any_skill_request(tmp_path, plan, marks, state):
    fake = Sessions(marks)
    result = evaluate(tmp_path, plan, fake)
    assert result.state == state
    assert [role for _, role in fake.calls] == ["base", "judge"] * len(marks)
    assert not list(tmp_path.glob("pair*"))
    assert "有 Skill 组启动 0 次" in report(plan, result)


@pytest.mark.parametrize("base,skill,outcome", [
    ("failed", "good", "solved"), ("failed", "weak", "solved"),
    ("weak", "good", "better"), ("good", "weak", "worse"),
    ("good", "failed", "lost"), ("failed", "failed", "same"),
    ("good", "good", "same"), ("unknown", "good", "unknown"),
])
def test_fresh_pairs_blind_reversal_and_offline_replay(tmp_path, plan, base, skill, outcome):
    fake = Sessions(["good", "failed", "weak"], base, skill)
    result = evaluate(tmp_path, plan, fake)
    assert [r for _, r in fake.calls[:6]] == ["base", "judge"] * 3
    assert result.state == "complete" and len(fake.calls) == 6 + 4 * 2
    assert [x["outcome"] for x in result.pairs] == [outcome, outcome]
    for n in ("01", "02"):
        first = fake.presented[f"pair-{n}-judge-1"]
        second = fake.presented[f"pair-{n}-judge-2"]
        assert first == second[::-1] and first[0] != first[1]
        assert all(value not in first for slot, values in fake.presented.items()
                   if slot.startswith("screen") for value in values)
    assert report(plan, evaluate(tmp_path, plan)) == report(plan, result)
    assert evaluate(tmp_path, plan, fake) == result and len(fake.calls) == 14
    if base == skill == "good":
        assert "筛选时的缺陷未复现" in report(plan, result)


def test_position_bias_is_not_evidence_of_an_improvement(tmp_path, plan):
    fake = Sessions(["weak", "failed"])

    def biased(cfg, slot, role, prompt):
        row = fake(cfg, slot, role, prompt)
        if slot.startswith("pair") and role == "judge":
            data = json.loads(row["answer"])
            data["X"]["grade"], data["Y"]["grade"] = "good", "failed"
            row["answer"] = json.dumps(data)
        return row

    results = evaluate(tmp_path, plan, biased)
    assert [p["outcome"] for p in results.pairs] == ["disagree", "disagree"]
    assert "改善 0 轮" in report(plan, results)


@pytest.mark.parametrize("mode", ["explicit", "auto"])
def test_an_answer_claiming_use_is_not_client_evidence(tmp_path, plan, mode):
    plan["config"]["mode"] = mode
    result = evaluate(tmp_path, plan, Sessions(["weak", "weak"], used=False))
    if mode == "explicit":
        assert result.state == "incomplete" and not result.pairs
        assert "缺少成功调用" in result.error
    else:
        assert len(result.pairs) == 2 and "安装组调用 0 次" in report(plan, result)


def test_an_interruption_preserves_work_and_only_allows_one_retry(tmp_path, plan):
    calls = []

    def fail(cfg, slot, role, message):
        calls.append(slot)
        return {"slot": slot, "seconds": 2, "excluded": ["timeout"]}

    for _ in range(3):
        results = evaluate(tmp_path, plan, fail)
        assert results.state == "incomplete" and not results.screen
    assert calls == ["screen-01-base"] * 2
    assert len(results.sessions) == 2
    assert "评测中断" in report(plan, results)


def test_bad_quote_does_not_replay_a_valid_answer(tmp_path, plan):
    fake = Sessions(["good", "good"])

    def invalid(cfg, slot, role, prompt):
        row = fake(cfg, slot, role, prompt)
        if role == "judge":
            row["answer"] = row["answer"].replace("结果", "编造")
        return row

    bad = evaluate(tmp_path, plan, invalid)
    assert bad.state == "incomplete" and not bad.screen
    assert evaluate(tmp_path, plan).state == "incomplete"
    assert evaluate(tmp_path, plan, fake).state == "easy"
    assert [role for _, role in fake.calls] == ["base", "judge", "judge", "base", "judge"]
    plan["question"] += "changed"
    with pytest.raises(ValueError, match="不符"):
        evaluate(tmp_path, plan, fake)


@pytest.mark.parametrize("payload", [
    'not json', '{}', '{"X":1,"X":2}', '{"X":null}',
    '{"X":{"grade":"good","reason":"yes","quote":"invented"}}',
    '{"X":{"grade":"correct","reason":"yes","quote":"sample"}}',
    '{"X":{"grade":"good","reason":"","quote":"sample"}}',
])
def test_unusable_reviews_are_rejected(payload):
    with pytest.raises(ValueError):
        grades(payload, {"X": "sample"})


def test_report_escapes_untrusted_content_and_links_to_local_files(tmp_path, plan):
    rows = evaluate(tmp_path, plan, Sessions(["failed", "weak"]))
    rows.screen[0]["reason"] = "![external](https://example.org/a.png)\n<b> | x"
    md = report(plan, rows)
    assert "![external]" not in md and "<b>" not in md
    for name in re.findall(r"\]\(([-.a-z0-9]+\.json)\)", md):
        if name != "manifest.json":
            assert (tmp_path / name).is_file()
