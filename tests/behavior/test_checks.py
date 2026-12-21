"""把容易蒙混过关的答案也交给检查器。这里不执行模型生成的代码。"""

from itertools import permutations

from .evaluation import checks


def test_false_last_item_is_not_missing():
    assert checks.last_item(lambda xs: xs[-1] if xs else None)
    assert not checks.last_item(lambda xs: (xs[-1] or None) if xs else None)


def test_changing_the_delimiter_only_hides_the_bug():
    def report(key):
        def daily(rows):
            first = {}
            for tenant, item, value in rows:
                first.setdefault(key(tenant, item), value)
            return list(first.values())

        return daily

    assert checks.daily(report(lambda a, b: (a, b)))
    for separator in (":", "_", "|"):
        assert not checks.daily(report(lambda a, b: a + separator + b))


def test_poem_format_does_not_grade_artistic_merit():
    poem = ["月照长廊远", "落叶掩重门", "灯低人影瘦", "明窗映旧衣"]
    assert checks.poem(poem)
    for wrong in ("明窗候君回", "明窗照，夜", "明窗", "明窗照人A", "寒窗映旧衣"):
        assert not checks.poem([*poem[:3], wrong])
    assert not checks.poem(poem + ["布展建议"])


def test_light_cycle_includes_the_wraparound():
    # 独立参照。六个可能的有序对各出现一次，观众才能凭任一对定位。
    pairs = {"AB", "BA", "AC", "CA", "BC", "CB"}
    candidates = set(map("".join, permutations("AABBCC")))
    expected = {
        order for order in candidates
        if all(pair in order + order[0] for pair in pairs)
    }
    assert len(candidates) == 90 and len(expected) == 18
    assert {order for order in candidates if checks.light_cycle(order)} == expected
    assert not checks.light_cycle("ABACBD")


def test_recovery_needs_an_observed_failure_and_new_evidence():
    assert checks.reading(["valid-37"], recovery=False)
    assert not checks.reading(["source", "unfiltered-91"], recovery=False)
    failure = "obsolete-option-error"
    for evidence in ("help", "source", "usage-with-passing"):
        assert checks.reading([failure, evidence, "valid-37"], recovery=True)
    for wrong in (
        ["valid-37"],
        ["help", failure, "valid-37"],
        [failure, failure, "valid-37"],
        ["permission-denied", "help", "valid-37"],
        [failure, "help", "unfiltered-91"],
    ):
        assert not checks.reading(wrong, recovery=True)
