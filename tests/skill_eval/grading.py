"""只提供匿名文本。评分顺序复原、筛题和比较均由程序执行。"""

import json
import re

GRADES = {"failed": "未解决", "weak": "可用但有缺陷", "good": "高质量", "unknown": "无法核验"}


def anonymous(answer):
    # 不传组别、工具日志或模型名。正文可能仍会间接透露方法。
    return re.sub(r"shannon[-_ ]?thinking|香农思维", "[方法]", answer, flags=re.I)


def judge_prompt(rubric, question, criteria, answers):
    data = {"题目": question, "参考资料": criteria, "答卷": answers}
    return rubric + "\n\n" + json.dumps(data, ensure_ascii=False)


def _unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("评审存在重复字段")
    return obj


def grades(text, answers):
    """拒绝额外标签、编造的引文及无效等级。格式错误不能当作答题失败。"""
    text = text.strip()
    fenced = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", text, re.S | re.I)
    result = json.loads(fenced[1] if fenced else text, object_pairs_hook=_unique)
    if not isinstance(result, dict) or result.keys() != answers.keys():
        raise ValueError("评审的答卷编号不匹配")
    for key, row in result.items():
        if (not isinstance(row, dict) or set(row) != {"grade", "quote", "reason"}
                or not all(isinstance(v, str) and v.strip() for v in row.values())
                or row["grade"] not in GRADES):
            raise ValueError("评审等级或证据字段无效")
        if " ".join(row["quote"].split()) not in " ".join(answers[key].split()):
            raise ValueError("评审引用的内容未出现在答卷中")
    return result


def screening(marks, confirmations):
    """每次评完一份就决策。筛题样本永远不进入正式成绩。"""
    if "unknown" in marks:
        return "unknown"
    if marks.count("good") >= confirmations:
        return "easy"
    if marks.count("failed") + marks.count("weak") >= confirmations:
        return "compare"
    return "continue"


def compare(reviews):
    """交换位置后的两次判定必须一致，不能挑选有利的一次。"""
    first, second = reviews
    if any(r["grade"] == "unknown" for pair in reviews for r in pair.values()):
        return "unknown"
    if any(first[g]["grade"] != second[g]["grade"] for g in first):
        return "disagree"
    before, after = first["base"]["grade"], first["skill"]["grade"]
    if before == after:
        return "same"
    if before == "failed":
        return "solved"
    if after == "failed":
        return "lost"
    return "better" if after == "good" else "worse"
