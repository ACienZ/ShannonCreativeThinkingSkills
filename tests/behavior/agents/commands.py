"""固定客户端权限。只在临时项目放入本组允许的资料。"""

import json
import shlex
import shutil
import sys
from pathlib import Path

from ..catalog import GUIDED, prepare

HERE = Path(__file__).resolve().parent
SKILL = HERE.parents[2] / "skills" / "shannon-thinking"
INSTRUCTIONS = HERE.parent / "instructions"
CLIENTS = {"claude": "claude", "codex": "codex", "agy": "agy"}


def instruction(name):
    return (INSTRUCTIONS / f"{name}.md").read_text(encoding="utf-8").strip()


def project(folder: Path, client: str, case: str, group: str) -> str:
    if group not in tuple("ABCDE") or (case in GUIDED and group != "E"):
        raise ValueError("Guided tasks require E. Choose an A–E group.")
    question = prepare(case, folder)
    if group in "CDE":
        skills = ".claude" if client == "claude" else ".agents"
        shutil.copytree(SKILL, folder / skills / "skills" / SKILL.name,
                        ignore=shutil.ignore_patterns(".DS_Store"))
    if group in "BD":
        name = {"claude": "CLAUDE.md", "codex": "AGENTS.md", "agy": "GEMINI.md"}[client]
        text = instruction("reminder" if group == "B" else "trigger")
        (folder / name).write_text(text + "\n", encoding="utf-8")
    if group == "E" and case not in GUIDED:
        question = instruction("explicit") + "\n\n" + question
    return instruction("boundary") + "\n\n" + question


def claude(folder: Path, prompt: str, model: str, effort: str) -> list[str]:
    # 钩子代码和记录都放在答题目录之外，不显示研究项目的路径。
    audit = folder.parent / "levels"
    script = shutil.copyfile(HERE / "effort.py", folder.parent / "effort.py")
    hook = shlex.join([sys.executable, "-I", "-B", str(script), str(audit)])
    hooks = {event: [{"hooks": [{"type": "command", "command": hook}]}]
             for event in ("PreToolUse", "Stop")}
    servers = {}
    allowed = ["Read(./**)", "Skill"]
    if (folder / "narrow.py").exists() or (folder / "report.py").exists():
        tool = shutil.copyfile(HERE / "exercise.py", folder.parent / "exercise.py")
        servers["exercise"] = {"command": sys.executable, "args": ["-I", "-B", str(tool)]}
        allowed.append("mcp__exercise__run")
    return [
        "claude", "--print", "--model", model, "--effort", effort, "--verbose",
        "--output-format", "stream-json", "--no-session-persistence",
        "--setting-sources", "project,local", "--settings", json.dumps({"hooks": hooks, "autoMemoryEnabled": False}),
        "--strict-mcp-config", "--mcp-config", json.dumps({"mcpServers": servers}),
        "--permission-mode", "dontAsk", "--tools", "Read,Skill", "--allowedTools",
        *allowed, "--", prompt,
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
