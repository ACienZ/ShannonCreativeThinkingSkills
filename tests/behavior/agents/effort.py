"""Claude Code 钩子。仅记录档位，自由题另限定可访问的项目 Skill。"""

import json
import sys
from pathlib import Path


def allowed(event, skill):
    tool = event.get("tool_name")
    args = event.get("tool_input", {})
    if tool == "Skill":
        return args.get("skill") == skill.name
    if tool == "Read":
        return Path(args.get("file_path", "")).resolve().is_relative_to(skill.resolve())
    return False


if __name__ == "__main__":
    event = json.load(sys.stdin)
    level = event.get("effort", {}).get("level")
    if level in {"low", "medium", "high", "xhigh", "max"}:
        with open(sys.argv[1], "a", encoding="utf-8") as file:
            print(level, file=file)
    if len(sys.argv) == 3 and event.get("hook_event_name") == "PreToolUse":
        if not allowed(event, Path(sys.argv[2])):
            print("Only the project skill is available for this question.", file=sys.stderr)
            sys.exit(2)
