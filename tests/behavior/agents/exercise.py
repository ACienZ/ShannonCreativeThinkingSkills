"""Claude 的本地 stdio 工具。只能运行当前题的两个固定程序，不提供通用终端。"""

import ast
import json
import shlex
import subprocess
import sys
from pathlib import Path


def replacement(line: str) -> str:
    """仅接受对 key 的单行赋值。只允许取两个字段、组成元组或拼接字符串。"""
    if len(line) > 256 or len(line.splitlines()) != 1:
        raise ValueError("Expected one replacement line")
    statement, = ast.parse(line.strip()).body
    if not isinstance(statement, ast.Assign) or len(statement.targets) != 1:
        raise ValueError("Expected one assignment")
    target = statement.targets[0]
    if not isinstance(target, ast.Name) or target.id != "key":
        raise ValueError("Only this fixture's key assignment can be replaced")
    for part in ast.walk(statement.value):
        if isinstance(part, ast.Name) and part.id in {"tenant", "item"}:
            continue
        if isinstance(part, ast.Constant) and isinstance(part.value, str):
            continue
        if isinstance(part, ast.FormattedValue) and part.format_spec is None:
            continue
        if not isinstance(part, (ast.Tuple, ast.Load, ast.BinOp, ast.Add, ast.JoinedStr)):
            raise ValueError("Unsupported expression in the read-only exercise")
    return ast.unparse(statement)


def execute(folder: Path, command: str, replace_line: str = "") -> dict:
    """不经过 shell。工具错误和程序正常报错分开返回。"""
    words = shlex.split(command)
    if len(words) < 2 or words[0] not in {"python", "python3"}:
        raise ValueError("Expected python3 and a project script")
    program = words[1].removeprefix("./")
    args = words[2:]
    if program not in {"report.py", "narrow.py"} or not (folder / program).is_file():
        raise ValueError("Use a script supplied with this exercise")
    cmd = [sys.executable, "-I", "-B"]
    if program == "narrow.py":
        # argparse 接收文件名，限制所有位置参数，防止借工具读取其他路径。
        if replace_line or any(
            x not in {"samples.tsv", "./samples.tsv", "A", "B", "-h"}
            and not x.startswith("--") for x in args
        ):
            raise ValueError("Only the provided samples.tsv and A/B are available")
        cmd.extend([program, *args])
    elif args:
        raise ValueError("report.py takes no arguments")
    elif replace_line:
        source = (folder / program).read_text(encoding="utf-8")
        edited = source.replace('key = f"{tenant}:{item}"', replacement(replace_line))
        cmd.extend(["-c", edited])
    else:
        cmd.append(program)
    proc = subprocess.run(cmd, cwd=folder, text=True, capture_output=True, timeout=5)
    return {"exit": proc.returncode, "stdout": proc.stdout.strip(), "stderr": proc.stderr.strip()}


def dispatch(request: dict, folder: Path) -> dict:
    method = request["method"]
    if method == "initialize":
        return {
            "protocolVersion": request["params"]["protocolVersion"],
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "exercise", "version": "1"},
        }
    if method == "ping":
        return {}
    if method == "tools/list":
        properties = {"command": {"type": "string", "description": "python3 script.py [arguments]"}}
        if (folder / "report.py").exists():
            properties["replace_line"] = {
                "type": "string",
                "description": "Optional single updated assignment line for the in-memory run.",
            }
        return {"tools": [{
            "name": "run",
            "description": "Run the provided Python script read-only. Returns its exit code and output.",
            "inputSchema": {
                "type": "object", "properties": properties, "required": ["command"],
                "additionalProperties": False,
            },
        }]}
    if method == "tools/call" and request["params"]["name"] == "run":
        args = request["params"]["arguments"]
        try:
            result = execute(folder, args["command"], args.get("replace_line", ""))
            return {"content": [{"type": "text", "text": json.dumps(result)}]}
        except (OSError, TypeError, SyntaxError, ValueError, subprocess.TimeoutExpired) as exc:
            return {"isError": True, "content": [{"type": "text", "text": str(exc)}]}
    raise ValueError("Method not found")


if __name__ == "__main__":
    for line in sys.stdin:
        message = json.loads(line)
        if "id" not in message:
            continue
        reply = {"jsonrpc": "2.0", "id": message["id"]}
        try:
            reply["result"] = dispatch(message, Path.cwd())
        except (KeyError, ValueError):
            reply["error"] = {"code": -32601, "message": "Method not found"}
        print(json.dumps(reply), flush=True)
