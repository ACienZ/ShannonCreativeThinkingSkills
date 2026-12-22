"""生成对照顺序，只有显式指定 --execute 才会启动本机已登录的客户端。"""

import argparse
import hashlib
import json
import os
import random
import re
import subprocess
import tempfile
import time
from pathlib import Path

from .agents.commands import CLIENTS, SKILL, command, project
from .agents.evidence import extract
from .catalog import ALL, CASES, GUIDED, INPUTS, RECOVERY

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"


def schedule(plan):
    cases, groups = plan["cases"], plan["groups"]
    if (not isinstance(cases, list) or not isinstance(groups, list) or not cases or not groups
            or not set(cases) <= set(ALL)):
        raise ValueError("Choose known cases and groups")
    recovery = bool(set(cases).intersection(RECOVERY))
    if recovery and not set(cases) <= set(RECOVERY):
        raise ValueError("Run staged tasks in a separate batch")
    if not set(groups) <= set("ABDEQM" if recovery else "ABCDE"):
        raise ValueError("Group not available for this task")
    if len(set(groups)) < len(groups) or len(set(cases)) < len(cases):
        raise ValueError("Duplicate groups or cases")
    if set(cases).intersection(GUIDED) and groups != ["E"]:
        raise ValueError("Guided tasks cannot measure implicit discovery")
    if plan["client"] not in CLIENTS or plan["effort"] not in {"low", "medium", "high"}:
        raise ValueError("Unknown client or effort")
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", plan["model"]):
        raise ValueError("Expected a model ID")
    if (not all(type(plan[name]) is int for name in ("seed", "timeout", "rounds"))
            or plan["timeout"] <= 0 or plan["rounds"] <= 0):
        raise ValueError("Expected positive timeout and number of rounds")
    rng = random.Random(plan["seed"])
    slots = []
    for number in range(1, plan["rounds"] + 1):
        for case in rng.sample(cases, len(cases)):
            for group in rng.sample(groups, len(groups)):
                for stage in (("-1", "-2", "-3") if recovery else ("",)):
                    slots.append(f"{number:02d}-{case}{stage}-{group}")
    return slots


def fingerprint():
    """只锁定会影响实验的文件，不把本机路径放进清单。"""
    files = {}
    for base in (HERE, SKILL):
        for path in sorted(base.rglob("*")):
            if (path.is_file() and not path.is_relative_to(RUNS)
                    and path.suffix in {".md", ".py", ".tsv", ".pdf"}):
                files[path.relative_to(HERE.parents[1]).as_posix()] = hashlib.sha256(
                    path.read_bytes()
                ).hexdigest()
    return files


def problems(plan, case, group, result):
    """会话能否纳入指定配置。没有通过任务本身不构成实验故障。"""
    reasons = []
    if not result.get("complete") or not result.get("answer"):
        reasons.append("incomplete")
    if result.get("malformed"):
        reasons.append("incomplete-log")
    if result.get("model") != plan["model"] or result.get("model_changed"):
        reasons.append("model-unverified")
    if set(result.get("levels", [])) != {plan["effort"]}:
        reasons.append("effort-unverified")
    if result.get("other_skill"):
        reasons.append("other-skill")
    if group in "AB" and (result.get("invoked") or result.get("reads") or result.get("listed")):
        reasons.append("unexpected-skill")
    if plan["client"] == "claude":
        if group in "CDEQM" and not result.get("listed"):
            reasons.append("missing-skill")
        if case in INPUTS and not result.get("exercise"):
            reasons.append("missing-exercise-tool")
        if result.get("denials"):
            reasons.append("permission-denied")
    if case in INPUTS and plan["client"] != "claude":
        reasons.append("tool-evidence-unverified")
    return reasons


def parts(slot):
    number, task = slot.split("-", 1)
    name, group = task.rsplit("-", 1)
    if name in ALL:
        return number, name, 1, group
    case, stage = name.rsplit("-", 1)
    if case not in RECOVERY or stage not in ("1", "2", "3"):
        raise ValueError("Unknown task or stage")
    return number, case, int(stage), group


def history(target, slot):
    """只重放同一轮、同一组已经交付的答复和新证据。缺答时不能跳步。"""
    number, case, stage, group = parts(slot)
    additions = []
    for previous in range(1, stage):
        key = f"{number}-{case}-{previous}-{group}"
        path = target / f"{key}.retry.json"
        if not path.exists():
            path = target / f"{key}.json"
        if not path.exists():
            return None
        record = json.loads(path.read_text(encoding="utf-8"))
        if record["slot"] != key:
            raise ValueError(f"Wrong history for {slot}")
        if record["excluded"]:
            return None
        additions.append("上一次的答复（仅作记录）\n" + record["answer"])
        filename = "second.md" if previous == 1 else "third.md"
        additions.append("用户的新消息\n" + (CASES / case / filename).read_text(encoding="utf-8").strip())
    return "\n\n".join(additions)


def trial(plan, slot, previous=""):
    _, case, _, group = parts(slot)

    def prepare(folder):
        prompt = project(folder, plan["client"], case, group)
        if previous:
            prompt += "\n\n" + previous
        return command(folder, plan["client"], prompt, plan["model"], plan["effort"], plan["timeout"])

    return session(plan, slot, case, group, prepare)


def session(plan, slot, case, group, prepare):
    """为每次调用创建独立项目，统一检查实际模型、档位和工具事件。"""
    client = plan["client"]
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="trial-") as temp:
        root = Path(temp).resolve()
        if root.is_relative_to(HERE.parents[1]):
            raise RuntimeError("Temporary projects must be outside the repository")
        if any((p / name).is_file() for p in root.parents
               for name in ("AGENTS.md", "AGENTS.override.md", "CLAUDE.md", "GEMINI.md")):
            raise RuntimeError("Unexpected instructions above the temporary directory")
        if any((p / name / "skills" / SKILL.name).exists() for p in (*root.parents, Path.home())
               for name in (".agents", ".codex", ".claude", ".gemini")):
            raise RuntimeError("A pre-existing Shannon skill would affect the comparison")
        folder = root / "project"
        args = prepare(folder)
        try:
            process = subprocess.run(
                args, cwd=folder, text=True, capture_output=True, stdin=subprocess.DEVNULL,
                env={**os.environ, "PWD": str(folder)}, timeout=plan["timeout"],
            )
        except subprocess.TimeoutExpired:
            return {"slot": slot, "excluded": ["timeout"], "seconds": round(time.monotonic() - started, 2)}
        record = extract(client, process.stdout, folder)
        record["seconds"] = round(time.monotonic() - started, 2)
        record["slot"] = slot
        if client == "claude" and (root / "levels").is_file():
            record["levels"] = sorted(set((root / "levels").read_text().splitlines()))
        record["excluded"] = problems(plan, case, group, record)
        if process.returncode:
            record["excluded"].append("client-error")
        return record


def save(file, data):
    with file.open("x", encoding="utf-8") as out:
        json.dump(data, out, ensure_ascii=False, indent=2)
        out.write("\n")


def batch(plan, name, limit=None, retry=False):
    slots = schedule(plan)
    if not re.fullmatch(r"[a-zA-Z0-9][\w-]*", name):
        raise ValueError("Choose a new local run name")
    target = RUNS / name
    if RUNS.is_symlink() or target.is_symlink():
        raise ValueError("Refuse to write through a symlink")
    version = subprocess.check_output([CLIENTS[plan["client"]], "--version"],
                                      text=True, stderr=subprocess.DEVNULL).strip()
    manifest = {"plan": plan, "order": slots, "version": version, "sha256": fingerprint()}
    target.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = target / "manifest.json"
    if not path.exists():
        save(path, manifest)
    elif json.loads(path.read_text(encoding="utf-8")) != manifest:
        raise RuntimeError("Inputs, client or plan changed. Use a new run name.")
    count = consecutive_failures = 0
    for slot in slots:
        path = target / f"{slot}.json"
        if path.exists():
            first = json.loads(path.read_text(encoding="utf-8"))
            if not retry or not {"timeout", "client-error", "incomplete"}.intersection(first["excluded"]):
                continue
            path = target / f"{slot}.retry.json"
            if path.exists():
                continue
        elif retry:
            continue
        previous = history(target, slot)
        if previous is None:
            continue
        record = trial(plan, slot, previous)
        save(path, record)
        count += 1
        print(path.stem, record["excluded"] or "recorded", record["seconds"], flush=True)
        consecutive_failures = consecutive_failures + 1 if record["excluded"] else 0
        if consecutive_failures >= 3:
            raise RuntimeError("Three excluded sessions in succession. Inspect the environment.")
        if limit and count >= limit:
            break


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("--execute", metavar="RUN", help="调用模型并保存到本机指定批次")
    parser.add_argument("--limit", type=int, help="此次最多新开多少次会话")
    parser.add_argument("--retry", action="store_true", help="仅补跑已核实的中断项，每项最多一次")
    args = parser.parse_args()
    plan = json.loads(args.config.read_text(encoding="utf-8"))
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    if args.execute:
        batch(plan, args.execute, args.limit, args.retry)
    else:
        slots = schedule(plan)
        print(*slots, sep="\n")
        print(f"{len(slots)} planned, no clients started")


if __name__ == "__main__":
    main()
