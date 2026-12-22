"""读取题目和配置，在首个会话前锁定本次对照条件。"""

import hashlib
import random
import re
import subprocess
import tomllib
from pathlib import Path

from tests.behavior.agents.commands import INSTRUCTIONS, SKILL

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
CONFIG = HERE / "config.toml"
QUESTION = HERE / "question.md"


def read_config(file):
    return validate(tomllib.loads(file.read_text(encoding="utf-8")))


def validate(cfg):
    if set(cfg) != {"mode", "confirmations", "rounds", "seed", "timeout", "solver", "judge"}:
        raise ValueError("缺少配置项或存在未知字段，请对照 config.toml")
    if cfg["mode"] not in ("auto", "explicit"):
        raise ValueError("mode 只能为 auto 或 explicit")
    for name in ("confirmations", "rounds", "seed", "timeout"):
        if type(cfg[name]) is not int or (name != "seed" and cfg[name] < 1):
            raise ValueError(f"请检查整数配置 {name}，次数和超时必须大于零")
    for role, required in (("judge", {"model", "effort"}), ("solver", {"client", "model", "effort"})):
        agent = cfg[role]
        if not isinstance(agent, dict) or set(agent) != required:
            raise ValueError(f"请检查 [{role}] 字段")
        if (not isinstance(agent["model"], str)
                or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", agent["model"])
                or agent["effort"] not in ("low", "medium", "high")):
            raise ValueError(f"请为 [{role}] 填写完整型号及 low、medium 或 high")
    solver = cfg["solver"]
    if solver["client"] not in ("claude", "agy"):
        raise ValueError("受测客户端仅支持 claude 或 agy")
    if solver["client"] == "agy" and not solver["model"].endswith("-" + solver["effort"]):
        raise ValueError("agy 的完整型号后缀必须与 effort 一致")
    return cfg


def order(cfg):
    """同一轮的作答先后与首评的展示顺序分别抽取，第二次评审反转顺序。"""
    rng = random.Random(cfg["seed"])
    groups = ["base", "skill"]
    return [{"solve": rng.sample(groups, 2), "review": rng.sample(groups, 2)}
            for _ in range(cfg["rounds"])]


def environment(cfg):
    # 自由题、个人配置和历史答卷均不参与扫描。它们有各自的批次快照。
    behavior = INSTRUCTIONS.parent
    files = [*(p for p in HERE.glob("*.py") if not p.name.startswith("test_")),
             *SKILL.rglob("*.md"), *SKILL.rglob("*.pdf"),
             *INSTRUCTIONS.glob("*.md"), behavior / "run.py", behavior / "catalog.py",
             *(behavior / "agents").glob("*.py"), behavior / "evaluation/results.py"]
    clients = {"claude", cfg["solver"]["client"]}
    versions = {c: subprocess.check_output([c, "--version"], text=True, timeout=15,
                                           stderr=subprocess.DEVNULL).strip() for c in sorted(clients)}
    return {
        "clients": versions,
        "sha256": {f.relative_to(HERE.parents[1]).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
                   for f in sorted(files)},
    }


def prepare(question, criteria, config):
    cfg = read_config(config)
    prompt = question.read_text(encoding="utf-8").strip()
    if not prompt:
        raise ValueError(f"请先将要评测的问题粘贴到 {question}")
    notes = criteria.read_text(encoding="utf-8").strip() if criteria else ""
    if criteria and (not notes or criteria.samefile(question)):
        raise ValueError("验收补充必须是独立且非空的文件")
    return {"question": prompt, "criteria": notes, "config": cfg, "order": order(cfg),
            "rubric": (HERE / "rubric.md").read_text(encoding="utf-8")}


def preview(plan):
    cfg = plan["config"]
    solver, judge = cfg["solver"], cfg["judge"]
    n, rounds = cfg["confirmations"], cfg["rounds"]
    mode = "指定使用" if cfg["mode"] == "explicit" else "安装并加短指令"
    return (
        f"受测 {solver['model']} / {solver['effort']}　评审 {judge['model']} / {judge['effort']}\n"
        f"只测无 Skill，累计 {n} 份高质量或 {n} 份实质缺陷就停止筛选，最多 {2*n-1} 次作答。\n"
        f"仅当缺陷达到门槛时，另做 {rounds} 轮无 Skill 与{mode}的配对对照。\n"
        f"含评分，正常筛选至多 {4*n-2} 个会话，正式对照另需 {4*rounds} 个。"
    )
