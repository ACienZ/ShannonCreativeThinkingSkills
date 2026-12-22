"""自由题和评审各用新会话。评审不能访问答题目录或调用工具。"""

from tests.behavior.agents.commands import apply_group, claude, command
from tests.behavior.run import session


def invoke(cfg, slot, role, message):
    judge = role == "judge"
    group = {"base": "A", "judge": "A", "skill": "D" if cfg["mode"] == "auto" else "E"}[role]
    agent = {"client": "claude", **cfg["judge" if judge else "solver"], "timeout": cfg["timeout"]}

    def prepare(folder):
        folder.mkdir(mode=0o700)
        client, model, effort = agent["client"], agent["model"], agent["effort"]
        prompt = message if judge else apply_group(folder, client, group, message)
        if client == "claude":
            return claude(folder, prompt, model, effort, purpose="judge" if judge else "question")
        return command(folder, client, prompt, model, effort, agent["timeout"])

    row = session(agent, slot, None, group, prepare)
    if judge and row.get("skill_count"):
        row["excluded"].append("评审意外载入技能列表")
    return row
