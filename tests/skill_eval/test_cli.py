"""入口、配置、权限与材料隔离。所有客户端响应均由本地测试生成。"""

import json
import subprocess
import sys
from fcntl import LOCK_EX, flock
from pathlib import Path
from types import SimpleNamespace

import pytest

from tests.behavior.agents import effort
from tests.skill_eval import __main__ as cli
from tests.skill_eval.client import invoke
from tests.skill_eval.plan import CONFIG, order, read_config


@pytest.fixture
def draft(tmp_path, monkeypatch):
    monkeypatch.setattr(cli, "RUNS", tmp_path / "runs")
    monkeypatch.setattr(cli, "QUESTION", tmp_path / "question.md")
    monkeypatch.setattr(cli, "environment", lambda cfg: {"version": "1"})
    return cli.QUESTION


def test_empty_question_and_preview_do_not_start_a_client(draft, monkeypatch, capsys):
    monkeypatch.setattr(cli, "environment", lambda _: pytest.fail("unexpected CLI check"))
    with pytest.raises(SystemExit):
        cli.main(["--run"])
    assert draft.read_text() == ""
    draft.write_text("只需粘贴这一题。")
    assert cli.main([]) == 0
    assert "仅预览" in capsys.readouterr().out and not cli.RUNS.exists()


@pytest.mark.parametrize("replacement", [
    ("rounds = 5", "rounds = 0"), ("timeout = 240", "timeout = false"),
    ("confirmations = 2", "confirmations = -2"), ("low", "highest"),
    ('"explicit"', '"all"'), ('"claude"', '"unknown"'),
    ('"claude"', '"agy"'), ("seed = 1952", "seeds = 1952"),
    ("claude-opus-5-5", "--not-a-model"),
])
def test_invalid_config_prevents_all_calls(tmp_path, replacement):
    config = tmp_path / "config.toml"
    config.write_text(CONFIG.read_text().replace(*replacement))
    with pytest.raises(ValueError):
        read_config(config)


def test_order_and_compatible_client_config(tmp_path):
    config = tmp_path / "config.toml"
    config.write_text(CONFIG.read_text().replace('"claude"', '"agy"').replace(
        "claude-sonnet-5-5", "gemini-4-neon-low"))
    plan = read_config(config)
    assert order(plan) == order(plan) != order({**plan, "seed": 7})
    assert all(sorted(p[k]) == ["base", "skill"] for p in order(plan) for k in ("solve", "review"))


def test_run_resume_and_offline_report_use_frozen_inputs(draft, tmp_path, monkeypatch):
    draft.write_text("原题")
    criteria = tmp_path / "criteria.md"
    criteria.write_text("仅评审可见")
    calls = []

    def fake(cfg, slot, role, prompt):
        calls.append(role)
        if role == "judge":
            assert "仅评审可见" in prompt and "原题" in prompt
            answer = '{"X":{"grade":"good","quote":"正确","reason":"符合要求"}}'
        else:
            assert prompt == "原题"
            answer = "正确"
        return {"slot": slot, "answer": answer, "seconds": 1,
                "excluded": ["timeout"] if len(calls) == 2 else []}

    monkeypatch.setattr(cli, "invoke", fake)
    assert cli.main(["--criteria", str(criteria), "--run"]) == 1
    batch, = cli.RUNS.iterdir()
    assert (batch / "report.md").is_file()
    draft.write_text("另一道题")
    criteria.unlink()
    with (batch / "manifest.json").open() as locked:
        flock(locked, LOCK_EX)
        with pytest.raises(SystemExit):
            cli.main(["--resume", batch.name])
    assert cli.main(["--resume", batch.name]) == 0
    assert calls == ["base", "judge", "judge", "base", "judge"]
    visible = (batch / "answers.md").read_text()
    assert "原题" in visible and "另一道题" not in visible and "仅评审可见" in visible
    assert visible.count("正确") == 2
    final = (batch / "report.md").read_bytes()
    monkeypatch.setattr(cli, "environment", lambda cfg: {"version": "changed"})
    with pytest.raises(SystemExit):
        cli.main(["--resume", batch.name])
    monkeypatch.setattr(cli, "environment", lambda _: pytest.fail("offline replay called a client"))
    assert cli.main(["--report", batch.name]) == 0
    assert final == (batch / "report.md").read_bytes()


@pytest.mark.parametrize("args", [
    ["--report", "../other"], ["--resume", ""], ["--resume", "a", "--run"],
    ["other.md", "--report", "test"], ["--resume", "a", "--criteria", "other.md"],
])
def test_invalid_batch_arguments_stop_before_running(draft, args):
    with pytest.raises(SystemExit):
        cli.main(args)
    assert not cli.RUNS.exists()


@pytest.mark.parametrize("role,mode", [
    ("judge", "explicit"), ("base", "explicit"), ("skill", "explicit"), ("skill", "auto"),
])
def test_session_isolation_and_permissions(tmp_path, monkeypatch, role, mode):
    cfg = {**read_config(CONFIG), "mode": mode}
    agent = cfg["judge" if role == "judge" else "solver"]
    monkeypatch.setattr(Path, "home", lambda: tmp_path)

    def fake(args, **kw):
        cwd = kw["cwd"]
        assert (cwd / ".claude/skills/shannon-thinking/SKILL.md").is_file() == (role == "skill")
        assert (cwd / "CLAUDE.md").exists() == (role == "skill" and mode == "auto")
        assert ("shannon-thinking" in args[-1]) == (role == "skill" and mode == "explicit")
        assert ("--restricted" in args) == (role == "judge")
        assert ("--disable-slash-commands" in args) == (role == "judge")
        assert args[args.index("--tools") + 1] == ("" if role == "judge" else "Read,Skill")
        assert "--no-session-persistence" in args and "--strict-mcp-config" in args
        assert not (cwd / "question.md").exists()
        (cwd.parent / "levels").write_text(agent["effort"])
        init = {"type": "system", "subtype": "init", "model": agent["model"],
                "skills": ["shannon-thinking"] if role == "skill" else []}
        final = {"type": "result", "is_error": False, "result": "answer"}
        return SimpleNamespace(stdout=json.dumps(init) + "\n" + json.dumps(final), returncode=0)

    monkeypatch.setattr(subprocess, "run", fake)
    assert not invoke(cfg, "sample", role, "原题")["excluded"]


def test_hook_permits_only_reads_from_the_local_skill(tmp_path):
    skill = tmp_path / "project/.claude/skills/shannon-thinking"
    skill.mkdir(parents=True)
    (skill / "outside").symlink_to(tmp_path)
    audit = tmp_path / "levels"

    def check(name, **args):
        event = {"hook_event_name": "PreToolUse", "effort": {"level": "low"},
                 "tool_name": name, "tool_input": args}
        return subprocess.run([sys.executable, "-I", "-B", effort.__file__, audit, skill],
                              input=json.dumps(event), text=True, capture_output=True).returncode

    assert check("Read", file_path=str(skill / "references/cases.md")) == 0
    assert check("Skill", skill=skill.name) == 0
    assert check("Skill", skill="other") == 2
    assert check("Read", file_path=str(skill / "outside/criteria.md")) == 2
    assert check("Read", file_path=str(skill / "../answer.md")) == 2
    assert check("Bash", command="echo test") == 2
    assert audit.read_text().splitlines() == ["low"] * 6
