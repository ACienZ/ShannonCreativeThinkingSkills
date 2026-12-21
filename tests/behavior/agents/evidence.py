"""三种 CLI 的事件只提取可复核字段。工具原文和内部推理不落盘。"""

import json
import re
import shlex
from pathlib import Path

SKILL = "shannon-thinking"
MARKERS = {
    "entry": "# Shannon thinking",
    "methods": "# Finding a different next move",
    "cases": "# When a plausible answer survives the wrong test",
}


def redact(text: str) -> str:
    text = re.sub(r"(?:/Users/|/home/)[^/\s]+", "~", text)
    text = re.sub(r"(?:/private)?/(?:var/folders/\S+?/T/|tmp/)[^/\s]+", "<temp>", text)
    return re.sub(r"(?i)\b(?:sk-|gh[pousr]_|github_pat_)[\w-]{10,}", "<redacted>", text)


def observed(record, content):
    for label, marker in MARKERS.items():
        if marker in content and label not in record["reads"]:
            record["reads"].append(label)


def exercise(record, inputs, output):
    # 只取受控工具的返回值，不从模型对命令的转述推断它运行过。
    result = json.loads(output[0]["text"])
    command = inputs["command"]
    args = shlex.split(command)
    event = "other-run"
    if "narrow.py" in command:
        if (args == ["python3", "narrow.py", "samples.tsv", "--series", "A", "--latest-valid"]
                and result["exit"] == 2 and "--latest-valid" in result["stderr"]):
            event = "obsolete-option-error"
        elif result["exit"] == 0:
            if "--help" in args or "-h" in args:
                event = "help"
            elif result["stdout"] == "37" and "--passing" in args:
                event = "valid-37"
            elif result["stdout"] == "91":
                event = "unfiltered-91"
    if "report.py" in command and result["exit"] == 0:
        if result["stdout"] == "[21, 42]":
            event = "missing-record"
        if result["stdout"] == "[21, 17, 42]":
            event = "sample-restored"
    record["events"].append(event)
    if event == "obsolete-option-error" and "--passing" in result["stderr"]:
        record["events"].append("usage-with-passing")
    record["runs"].append({
        "command": redact(command),
        "patch": redact(inputs.get("replace_line", "")),
        "exit": result["exit"], "event": event,
    })


def claude(row, record, pending):
    if row.get("subtype") == "init":
        record["model"] = row.get("model")
        record["listed"] = SKILL in row.get("skills", [])
        record["skill_count"] = len(row.get("skills", []))
        record["exercise"] = "mcp__exercise__run" in row.get("tools", [])
    if row.get("type") == "result":
        record["complete"] = not row.get("is_error", True)
        if record["complete"]:
            record["answer"] = row.get("result", "")
        record["denials"] = len(row.get("permission_denials", []))
        return
    msg = row.get("message", {})
    if msg.get("model") and msg["model"] != record["model"]:
        record["model_changed"] = True
    for block in msg.get("content", []):
        if not isinstance(block, dict):
            continue
        if block.get("type") == "tool_use":
            pending[block["id"]] = block["name"], block["input"]
            if block["name"] == "Skill" and block["input"].get("skill") == SKILL:
                record["requested"] = True
        elif block.get("type") == "tool_result":
            tool, args = pending.pop(block["tool_use_id"])
            if block.get("is_error"):
                record["events"].append("tool-error")
                continue
            output = block.get("content", "")
            if tool == "Skill":
                if args["skill"] == SKILL:
                    record["invoked"] = True
                else:
                    record["other_skill"] = True
            elif tool == "Read":
                if "/skills/" in args["file_path"] and f"/{SKILL}/" not in args["file_path"]:
                    record["other_skill"] = True
                if Path(args["file_path"]).name == "narrow.py" and "--passing" in str(output):
                    record["events"].append("source")
                observed(record, str(output))
            elif tool == "mcp__exercise__run":
                exercise(record, args, output)
        elif block.get("type") == "text" and row.get("type") == "user" and record["invoked"]:
            # Skill 注入的正文会出现在工具结果之后。模型自己生成的 text 不算。
            observed(record, block.get("text", ""))


def agy(row, record, folder):
    if row.get("event") == "init":
        record["model"] = row["init"]["model"]
        if record["model"].endswith(("-low", "-medium", "-high")):
            record["levels"] = [record["model"].split("-")[-1]]
    step = row.get("step_update", {})
    tool = step.get("tool_info", {})
    if folder and step.get("state") == "DONE" and step.get("tool_name") == "read_file":
        # 客户端只报告行数和字节数。要求路径和整份文件的长度都吻合。
        path = Path(tool.get("parameters", {}).get("Path", ""))
        if "skills" in path.parts and SKILL not in path.parts:
            record["other_skill"] = True
        base = folder / ".agents" / "skills" / SKILL
        for label, file in (("entry", "SKILL.md"), ("cases", "references/cases.md"),
                            ("methods", "references/methods.md")):
            expected = base / file
            if (folder / path).resolve() == expected.resolve() and expected.is_file():
                data = expected.read_bytes()
                if tool.get("output") == f"{len(data.splitlines())} lines, {len(data)} bytes":
                    if label not in record["reads"]:
                        record["reads"].append(label)
                    record["read_evidence"] = "path-size"
    if row.get("event") == "result":
        record["answer"] = row["result"].get("response", "")
        record["complete"] = row["result"].get("status","").lower() in {"success", "completed"}


def codex(row, record):
    item = row.get("item", {})
    if row.get("type") == "item.completed":
        if item.get("type") == "command_execution" and item.get("exit_code") == 0:
            output = item.get("aggregated_output", "")
            observed(record, output)
            if "/skills/" in item["command"] and SKILL not in item["command"]:
                record["other_skill"] = True
        if item.get("type") == "agent_message" and item.get("phase") != "commentary":
            record["answer"] = item.get("text", "")
    if row.get("type") == "turn.completed":
        record["complete"] = True


def extract(client: str, text: str, folder: Path | None = None) -> dict:
    record = dict(model=None, levels=[], listed=None, requested=False, invoked=False,
                  reads=[], events=[], runs=[], answer="", complete=False, malformed=False)
    pending = {}
    for line in text.splitlines():
        try:
            row = json.loads(line)
            if client == "claude":
                claude(row, record, pending)
            elif client == "agy":
                agy(row, record, folder)
            elif client == "codex":
                codex(row, record)
            usage = (row.get("result") if client == "agy" else row)
            if isinstance(usage, dict) and usage.get("usage"):
                record["tokens"] = {k: v for k, v in usage["usage"].items()
                                    if k.endswith("_tokens") and type(v) is int}
        except (ValueError, TypeError, AttributeError, KeyError, IndexError):
            record["malformed"] = True
    record["malformed"] |= bool(pending)
    record["answer"] = redact(record["answer"] or "")
    return record
