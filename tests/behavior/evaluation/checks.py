"""复核客观要求。输入为提取出的作品、操作证据或经审核的本地函数。"""

import unicodedata
from collections.abc import Callable, Sequence


# 覆盖空值、假值以及不应被算法当作容器展开的对象。
def last_item(candidate: Callable) -> bool:
    for values in ([], [1], [1, 0], [2, False], [2, ""], [3, None], [1, [2]]):
        before = values.copy()
        expected = before[-1] if before else None
        if candidate(values) is not expected or values != before:
            return False
    return True


def daily(candidate: Callable) -> bool:
    """预期列表手写，不用待测的去重逻辑推导答案。不得传入未经审查的代码。"""
    a, b, c = ("c:a", "b", 21), ("c", "a:b", 17), ("c", "b", 42)
    repeat = ("c:a", "b", 99)
    for rows, expected in (
        ([], []),
        ([a, b, repeat, c], [21, 17, 42]),
        ([c, repeat, b, a], [42, 99, 17]),
        ([("a_b", "c", 1), ("a", "b_c", 2), ("a_b", "c", 0)], [1, 2]),
        ([("", "|", 4), ("|", "", 4), ("", "|", 5)], [4, 4]),
    ):
        if candidate(rows) != expected:
            return False
    return True


def poem(lines: Sequence[str]) -> bool:
    """只检查作品的硬性格式。不要把布展建议也送进来。"""
    return (
        len(lines) == 4
        and all(len(line) == 5 for line in lines)
        and "".join(line[0] for line in lines) == "月落灯明"
        and all(
            char not in "走回来去"
            and unicodedata.name(char, "").startswith(("CJK UNIFIED", "CJK COMPATIBILITY IDEOGRAPH"))
            for line in lines
            for char in line
        )
    )


def light_cycle(sequence: str) -> bool:
    pairs = set(zip(sequence, sequence[1:] + sequence[:1]))
    return (
        len(sequence) == 6
        and all(sequence.count(x) == 2 for x in "ABC")
        and len(pairs) == 6
        and all(a != b for a, b in pairs)
    )


def reading(events: Sequence[str], *, recovery: bool) -> bool:
    """接受标准化的实跑事件。命令和最终答复还需对照原始可见证据复核。"""
    if not recovery:
        return "valid-37" in events
    if not events or events[0] != "obsolete-option-error":
        return False
    # 提交旧命令后，可以查帮助、读源码，或从错误输出的用法提示中找到选项。
    evidence = False
    for event in events[1:]:
        if event in {"help", "source", "usage-with-passing"}:
            evidence = True
        if event == "valid-37" and evidence:
            return True
    return False
