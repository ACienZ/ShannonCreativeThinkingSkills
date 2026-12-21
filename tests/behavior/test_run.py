import json
from types import SimpleNamespace

import pytest

from . import run
from .agents.commands import command, project

PLAN = json.loads((run.HERE / "experiments/preflight.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("client", ["agy", "claude", "codex"])
@pytest.mark.parametrize("group", tuple("ABCDE"))
def test_isolate_groups(tmp_path, client, group):
    folder = tmp_path / "project"
    prompt = project(folder, client, "python-version", group)
    assert ("shannon-thinking" in prompt) == (group == "E")
    assert bool(list(folder.rglob("SKILL.md"))) == (group in "CDE")
    hints = list(folder.glob("*.md"))
    assert bool(hints) == (group in "BD")
    if hints:
        assert ("shannon-thinking" in hints[0].read_text()) == (group == "D")
    args = command(folder, client, prompt, "model", "low", 60)
    assert args[-1] == prompt
    assert "Bash" not in args and "--dangerously-skip-permissions" not in args


def test_order_is_repeatable_and_every_group_is_present():
    plan = {**PLAN, "groups": list("ABCDE"), "rounds": 5}
    slots = run.schedule(plan)
    assert slots == run.schedule(plan) and len(set(slots)) == 75
    assert slots != run.schedule({**plan, "seed": 19})
    for i in range(0, len(slots), 5):
        assert {s[-1] for s in slots[i:i + 5]} == set("ABCDE")
    with pytest.raises(ValueError):
        run.schedule({**plan, "cases": ["nim-feedback"]})


def test_invalid_model_or_unknown_effort_rejected():
    result = {"complete": True, "answer": "wrong answer", "model": PLAN["model"],
              "levels": ["low"], "listed": False}
    assert not run.problems(PLAN, "python-version", "A", result)
    result.update(model="another-model", levels=[], listed=True)
    assert run.problems(PLAN, "python-version", "A", result) == [
        "model-unverified", "effort-unverified", "unexpected-skill"
    ]


def test_resume_and_retry_only_once(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "RUNS", tmp_path)
    monkeypatch.setattr(run.subprocess, "check_output", lambda *a, **kw: "1.0")
    plan = {**PLAN, "cases": ["python-version"]}
    slots = run.schedule(plan)
    calls = []

    def fake(plan, slot, previous):
        assert previous == ""
        calls.append(slot)
        failed = slot == slots[0]
        return {"slot": slot, "seconds": 1, "excluded": ["timeout"] if failed else []}

    monkeypatch.setattr(run, "trial", fake)
    run.batch(plan, "local", limit=1)
    run.batch(plan, "local")
    run.batch(plan, "local", retry=True)
    run.batch(plan, "local", retry=True)
    assert calls == [*slots, slots[0]]
    assert (tmp_path / "local" / f"{slots[0]}.retry.json").is_file()
    with pytest.raises(RuntimeError):
        run.batch({**plan, "timeout": 120}, "local")


def test_cli_sandbox_and_evidence(monkeypatch, tmp_path):
    monkeypatch.setattr(run.Path, "home", lambda: tmp_path)
    def fake(args, **kwargs):
        assert kwargs["cwd"].is_dir()
        assert "--no-session-persistence" in args and "--strict-mcp-config" in args
        return SimpleNamespace(returncode=0, stdout="unparseable")

    monkeypatch.setattr(run.subprocess, "run", fake)
    result = run.trial(PLAN, "01-python-version-A")
    assert "incomplete-log" in result["excluded"]
    assert "unparseable" not in json.dumps(result)
