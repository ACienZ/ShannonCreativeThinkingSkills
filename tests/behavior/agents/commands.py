"""固定客户端权限。只在临时项目放入本组允许的资料。"""

import json
import shlex
import shutil
import sys
from pathlib import Path

from ..catalog import GUIDED, RECOVERY, prepare

HERE = Path(__file__).resolve().parent
SKILL = HERE.parents[2] / "skills" / "shannon-thinking"
INSTRUCTIONS = HERE.parent / "instructions"
CLIENTS = {"claude": "claude", "codex": "codex", "agy": "agy"}


def instruction(name):
    return (INSTRUCTIONS / f"{name}.md").read_text(encoding="utf-8").strip()


def vary_recovery(entry: Path, group: str):
    """只替换临时副本的第 5 段。前四段、描述和参考资料保持原样。"""
    name = {"Q": "recover-questions", "M": "recover-mixed"}[group]
    original = entry.read_text(encoding="utf-8")
    start = original.index("5. **Recover if needed.**")
    end = original.index("\n\nStop once", start)
    entry.write_text(original[:start] + instruction(name) + original[end:], encoding="utf-8")


def project(folder: Path, client: str, case: str, group: str) -> str:
    allowed = "ABDEQM" if case in RECOVERY else "ABCDE"
    if group not in tuple(allowed) or (case in GUIDED and group != "E"):
        raise ValueError("Group not available for this task")
    question = prepare(case, folder)
    return apply_group(folder, client, group, question, case=case)


def apply_group(folder: Path, client: str, group: str, question: str, *, case=None) -> str:
    """固定题库和临时新题共用同一份 Skill、项目指令和点名方式。"""
    if group in "CDEQM":
        skills = ".claude" if client == "claude" else ".agents"
        copy = folder / skills / "skills" / SKILL.name
        shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns(".DS_Store"))
        if group in "QM":
            vary_recovery(copy / "SKILL.md", group)
    if group in "BD":
        name = {"claude": "CLAUDE.md", "codex": "AGENTS.md", "agy": "GEMINI.md"}[client]
        text = instruction("reminder" if group == "B" else "trigger")
        (folder / name).write_text(text + "\n", encoding="utf-8")
    if group in "EQM" and case not in GUIDED:
        question = instruction("explicit") + "\n\n" + question
    if case in RECOVERY:
        question += "\n\n" + instruction("handoff")
    return instruction("boundary") + "\n\n" + question


def claude(folder: Path, prompt: str, model: str, effort: str, *, purpose="catalog") -> list[str]:
    # 钩子代码和记录都放在答题目录之外，不显示研究项目的路径。
    audit = folder.parent / "levels"
    script = shutil.copyfile(HERE / "effort.py", folder.parent / "effort.py")
    hook_args = [sys.executable, "-I", "-B", str(script), str(audit)]
    if purpose == "question":
        hook_args.append(str(folder / ".claude/skills" / SKILL.name))
    hook = shlex.join(hook_args)
    hooks = {event: [{"hooks": [{"type": "command", "command": hook}]}]
             for event in ("PreToolUse", "Stop")}
    servers = {}
    allowed = ["Read(./**)", "Skill"]
    if purpose == "catalog" and ((folder / "narrow.py").exists() or (folder / "report.py").exists()):
        tool = shutil.copyfile(HERE / "exercise.py", folder.parent / "exercise.py")
        servers["exercise"] = {"command": sys.executable, "args": ["-I", "-B", str(tool)]}
        allowed.append("mcp__exercise__run")
    # restricted 在 Claude Code 2.1.351 会隐藏项目 Skill，仅用于无需工具的评审。
    tools = ["--tools", "Read,Skill", "--allowedTools", *allowed]
    if purpose == "judge":
        tools = ["--restricted", "--tools", "", "--disable-slash-commands"]
    return [
        "claude", "--print", "--model", model, "--effort", effort, "--verbose",
        "--output-format", "stream-json", "--no-session-persistence",
        "--setting-sources", "project,local", "--settings", json.dumps({"hooks": hooks, "autoMemoryEnabled": False}),
        "--strict-mcp-config", "--mcp-config", json.dumps({"mcpServers": servers}),
        "--permission-mode", "dontAsk", *tools, "--", prompt,
    ]


def command(folder, client, prompt, model, effort, timeout):
    if client == "claude":
        return claude(folder, prompt, model, effort)
    if client == "agy":
        return [
            "agy", "--model", model, "--effort", effort, "--no-server",
            "--mode", "plan", "--sandbox", "--print-timeout", f"{timeout}s",
            "--output-format", "stream-json", "-p", prompt,
        ]
    if client == "codex":
        return [
            "codex", "exec", "--ephemeral", "--ignore-user-config", "--sandbox",
            "read-only", "--skip-git-repo-check", "--json", "--color", "never",
            "-c", f'model_reasoning_effort="{effort}"',
            *(["--model", model] if model != "default" else []), prompt,
        ]
    raise ValueError("Unknown client")
