"""根据可复核记录生成中文报告，运行不完整时也保留已取得的证据。"""

import html
import re
from collections import Counter

from tests.behavior.evaluation.results import trigger

from .grading import GRADES

OUTCOMES = {"solved": "从未解决到解决", "lost": "从解决到未解决", "better": "方案改善",
            "worse": "方案退步", "same": "同档", "unknown": "无法核验", "disagree": "评审分歧"}
TRIGGERS = {"invoked": "成功调用", "entry-read": "读取入口", "not-observed": "未观察到", "unknown": "未知"}


def text(value):
    # 答卷和评语是外来文本，避免在报告中生成链接、图片或新的表格行。
    value = html.escape(" ".join(value.split()), quote=False)
    return re.sub(r"([\\`*_\[\]|~])", r"\\\1", value)


def conclusion(results, mode):
    if results.state == "easy":
        return "题目对当前模型区分度不足。无 Skill 的高质量答卷已达到筛选门槛，停止对照。"
    if results.state == "unknown":
        return "筛选暂停。请补充题目材料或验收依据后重新运行。"
    if results.state != "complete":
        return "评测中断。" + text(results.error)
    counts = Counter(pair["outcome"] for pair in results.pairs)
    if mode == "auto" and all(p["trigger"] == "not-observed" for p in results.pairs):
        return "安装组调用 0 次。下表列出两种配置下的交付结果。"
    if counts["unknown"] or counts["disagree"]:
        return f"待复核 {counts['unknown'] + counts['disagree']} 轮，详见逐轮评分。"
    gains = counts["solved"] + counts["better"]
    losses = counts["lost"] + counts["worse"]
    if gains and losses:
        return "同一道题上同时观察到改善与退步，方向不稳定。"
    if gains >= 2:
        return "在本题上重复观察到改善，未见退步。"
    if losses >= 2:
        return "在本题上重复观察到退步，未见改善。"
    if gains or losses:
        return "有一轮改善。" if gains else "有一轮退步。"
    if all(p["reviews"][0]["base"]["grade"] == "good" for p in results.pairs):
        return "两组正式答卷均获高质量评级，筛选时的缺陷未复现。"
    if all(p["reviews"][0]["base"]["grade"] == "failed" for p in results.pairs):
        return f"共 {len(results.pairs)} 轮，两组均未解决本题。"
    return "每轮两组的评级都相同。"


def evidence(mark):
    return f"“{text(mark['quote'])}”　{text(mark['reason'])}"


def cost(rows):
    inputs = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")
    seconds = sum(r["seconds"] for r in rows)
    usage = [r.get("tokens", {}) for r in rows]
    if not all("input_tokens" in t and "output_tokens" in t for t in usage):
        return f"{len(rows)} | {seconds:.1f} | 未完整报告 | 未完整报告"
    incoming = sum(t.get(k, 0) for t in usage for k in inputs)
    outgoing = sum(t["output_tokens"] for t in usage)
    return f"{len(rows)} | {seconds:.1f} | {incoming} | {outgoing}"


def answers(plan, results):
    """把原题和完整答卷导出为纯文本代码块，方便人工检查上下文。"""
    def block(value):
        # 即使任务本身含有 Markdown 代码块，也不能提前结束外层代码块。
        fence = "`" * (max([2, *map(len, re.findall(r"`+", value))]) + 1)
        return [fence + "text", value, fence, ""]

    lines = ["# 单题评测答卷", "", "[返回评分报告](report.md)", "", "## 原题", "",
             *block(plan["question"])]
    if plan["criteria"]:
        lines += ["## 仅供评审的参考资料", "", *block(plan["criteria"])]
    for name, row in results.sessions.items():
        if row["role"] == "judge" or row["excluded"]:
            continue
        stage, number, role = row["slot"].split("-")
        phase = "筛选" if stage == "screen" else "正式对照"
        label = "无 Skill" if role == "base" else "有 Skill"
        lines += [f"## {phase} {number} · {label}", "", f"[客户端记录]({name})", "",
                  *block(row["answer"])]
    return "\n".join(lines)


def report(plan, results):
    def source(slot):
        retry = slot + ".retry.json"
        return retry if retry in results.sessions else slot + ".json"

    cfg = plan["config"]
    solver, judge = cfg["solver"], cfg["judge"]
    explicit = cfg["mode"] == "explicit"
    mode = "指定使用 Skill" if explicit else "安装并添加短指令"
    rows = list(results.sessions.values())
    skill = [r for r in rows if r["role"] == "skill"]
    valid = [r for r in skill if not r["excluded"]]
    observed = sum(trigger(r) in ("invoked", "entry-read") for r in valid)
    lines = [
        "# Shannon Thinking 单题评测", "", "**" + conclusion(results, cfg["mode"]) + "**", "",
        f"- 受测 `{solver['model']}` / {solver['effort']}，评审 `{judge['model']}` / {judge['effort']}。",
        f"- 对照方式为无 Skill 与{mode}。计划 {cfg['rounds']} 轮，完成 {len(results.pairs)} 轮。",
        f"- 有 Skill 组启动 {len(skill)} 次。有效 {len(valid)} 次，其中 {observed} 次有调用或入口读取证据。",
        "- [原题与完整答卷](answers.md) · [评分标准、配置、顺序及版本](manifest.json)",
        "", "## 无 Skill 筛选", "",
        f"先累计 {cfg['confirmations']} 份高质量，或 {cfg['confirmations']} 份存在实质缺陷的答卷。筛选不计入正式成绩。",
        "", "| 答卷 | 评级 | 原文与核查依据 |", "| --- | --- | --- |",
    ]
    for i, mark in enumerate(results.screen, 1):
        link = source(f"screen-{i:02d}-base")
        lines.append(f"| [第 {i} 次]({link}) | {GRADES[mark['grade']]} | {evidence(mark)} |")

    if results.pairs:
        counts = Counter(p["outcome"] for p in results.pairs)
        gains = counts["solved"] + counts["better"]
        losses = counts["lost"] + counts["worse"]
        uncertain = counts["unknown"] + counts["disagree"]
        agreed = [pair["reviews"][0] for pair in results.pairs
                  if pair["outcome"] not in ("unknown", "disagree")]
        lines += [
            "", "## 正式对照", "",
            f"改善 {gains} 轮（其中 {counts['solved']} 轮从未解决到解决），同档 {counts['same']} 轮，"
            f"退步 {losses} 轮（其中 {counts['lost']} 轮变为未解决），无法判定 {uncertain} 轮。", "",
            "可用但有缺陷与高质量都算解决。两份评分有分歧时按首次和交换顺序后的结果分别列出。", "",
            "| 轮次 | 无 Skill | 有 Skill | 使用证据 | 比较结果 |", "| --- | --- | --- | --- | --- |",
        ]
        for i, pair in enumerate(results.pairs, 1):
            links = []
            for group in ("base", "skill"):
                labels = [GRADES[r[group]["grade"]] for r in pair["reviews"]]
                label = labels[0] if labels[0] == labels[1] else " / ".join(labels)
                link = source(f"pair-{i:02d}-{group}")
                links.append(f"[{label}]({link})")
            lines.append(f"| {i} | {links[0]} | {links[1]} | {TRIGGERS[pair['trigger']]} | {OUTCOMES[pair['outcome']]} |")
        if agreed:
            lines += ["", "仅统计两次评级一致、两份答卷都能判定的轮次。", ""]
            for group, label in (("base", "无 Skill"), ("skill", "有 Skill")):
                grades = Counter(r[group]["grade"] for r in agreed)
                solved = grades["weak"] + grades["good"]
                lines.append(f"- {label}　解决 {solved}/{len(agreed)}，其中高质量 {grades['good']} 份。")
        lines += ["", "## 各轮判定依据", ""]
        for i, pair in enumerate(results.pairs, 1):
            lines += [f"### 第 {i} 轮 · {OUTCOMES[pair['outcome']]}", ""]
            for j, review in enumerate(pair["reviews"], 1):
                for g, label in (("base", "无 Skill"), ("skill", "有 Skill")):
                    mark = review[g]
                    link = source(f"pair-{i:02d}-judge-{j}")
                    lines.append(f"- [评审 {j}]({link}) · {label} · {GRADES[mark['grade']]}　{evidence(mark)}")
            lines.append("")

    lines += ["", "## 会话开销", "", "| 用途 | 会话 | 累计秒数 | 输入 token（含缓存） | 输出 token |",
              "| --- | ---: | ---: | ---: | ---: |"]
    for role, label in (("base", "无 Skill（含筛选）"), ("skill", "有 Skill"), ("judge", "评审")):
        lines.append(f"| {label} | {cost([r for r in rows if r['role'] == role])} |")
    for name, row in results.sessions.items():
        if row["excluded"]:
            lines += ["", f"[{name}]({name}) 未计分，{text('、'.join(row['excluded']))}。"]
    return "\n".join(lines) + "\n"
