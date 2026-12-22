"""先筛题，再采集完全独立的对照答卷。离线复算也走这一条路径。"""

import hashlib
import json
from dataclasses import dataclass, field

from tests.behavior.evaluation.results import trigger
from tests.behavior.run import save

from .grading import GRADES, anonymous, compare, grades, judge_prompt, screening


class Incomplete(Exception):
    """缺少有效会话时停止，不把运行环境的问题算作任务失败。"""


@dataclass
class Results:
    state: str = "incomplete"
    screen: list = field(default_factory=list)
    pairs: list = field(default_factory=list)
    sessions: dict = field(default_factory=dict)
    error: str = ""


def record(folder, plan, results, invoke, slot, role, prompt, answers=None):
    """一个步骤只接受一份有效记录。显式恢复时允许补一次无效调用。"""
    digest = hashlib.sha256(prompt.encode()).hexdigest()
    for suffix in ("", ".retry"):
        path = folder / f"{slot}{suffix}.json"
        if path.is_symlink():
            raise ValueError(f"会话记录不能是符号链接 {path.name}")
        cached = path.exists()
        if cached:
            row = json.loads(path.read_text(encoding="utf-8"))
            if (row["slot"], row["role"], row["prompt_sha256"]) != (slot, role, digest):
                raise ValueError(f"{path.name} 与本次输入不符")
        elif not invoke:
            raise Incomplete(f"{slot} 缺少有效记录")
        else:
            print(f"正在运行 {path.stem}", flush=True)
            row = invoke(plan["config"], slot, role, prompt)
            row.update(role=role, prompt_sha256=digest)
            if answers and not row["excluded"]:
                try:
                    grades(row["answer"], answers)
                except ValueError as exc:
                    row["excluded"].append(f"评审格式或引文无效 ({exc})")
            save(path, row)

        results.sessions[path.name] = row
        if not row["excluded"]:
            return row
        if not cached or suffix or (not invoke and not (folder / f"{slot}.retry.json").exists()):
            raise Incomplete(f"{path.name} 无效，{', '.join(row['excluded'])}")


def evaluate(folder, plan, invoke=None):
    results = Results()
    cfg = plan["config"]

    def solve(slot, group):
        return record(folder, plan, results, invoke, slot, group, plan["question"])

    def review(slot, groups, replies):
        labels = dict(zip("XY", groups))
        answers = {k: anonymous(replies[g]["answer"]) for k, g in labels.items()}
        prompt = judge_prompt(plan["rubric"], plan["question"], plan["criteria"], answers)
        row = record(folder, plan, results, invoke, slot, "judge", prompt, answers)
        marks = grades(row["answer"], answers)
        return {g: marks[k] for k, g in labels.items()}

    try:
        # 先取得足够证据再开启任何有 Skill 的会话。条件不明时宁可停下。
        for n in range(1, 2 * cfg["confirmations"]):
            prefix = f"screen-{n:02d}"
            answer = solve(prefix + "-base", "base")
            mark = review(prefix + "-judge", ["base"], {"base": answer})["base"]
            results.screen.append(mark)
            decision = screening([m["grade"] for m in results.screen], cfg["confirmations"])
            if invoke:
                print(f"筛选第 {n} 次　{GRADES[mark['grade']]}", flush=True)
            if decision in ("easy", "unknown"):
                results.state = decision
                return results
            if decision == "compare":
                break

        for n, parts in enumerate(plan["order"], 1):
            prefix = f"pair-{n:02d}"
            replies = {}
            for group in parts["solve"]:
                reply = solve(prefix + "-" + group, group)
                if (group == "skill" and cfg["mode"] == "explicit"
                        and trigger(reply) not in ("invoked", "entry-read")):
                    raise Incomplete(f"{prefix} 已指定使用，但缺少成功调用或读取入口的证据。请检查客户端。")
                replies[group] = reply

            # 第二位次的评审看不到第一份意见。先还原答卷所属组别，再比较等级。
            first = parts["review"]
            reviews = [review(f"{prefix}-judge-{i}", groups, replies)
                       for i, groups in enumerate((first, first[::-1]), 1)]
            results.pairs.append({"reviews": reviews, "outcome": compare(reviews),
                                  "trigger": trigger(replies["skill"])})
        results.state = "complete"
    except Incomplete as exc:
        results.error = str(exc)
    return results
