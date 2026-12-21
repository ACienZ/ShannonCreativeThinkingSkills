"""Claude Code 只读钩子。记录本次实际生效的档位，不转存事件或对话。"""

import json
import sys


if __name__ == "__main__":
    event = json.load(sys.stdin)
    level = event.get("effort", {}).get("level")
    if level in {"low", "medium", "high", "xhigh", "max"}:
        with open(sys.argv[1], "a", encoding="utf-8") as file:
            print(level, file=file)
