"""用示例题面独立计算最优排程，避免把评审给出的数值作为标准答案。"""

from itertools import permutations

from tests.skill_eval.plan import HERE


def test_print_queue_reference():
    folder = HERE / "examples"
    rows = (folder / "print-queue.md").read_text(encoding="utf-8").splitlines()
    jobs = {}
    for row in [line for line in rows if line.startswith("|")][2:]:
        job, color, duration, due, weight = map(str.strip, row.strip("|").split("|"))
        jobs[job] = (color, int(duration), int(due), int(weight))

    def calculate(order):
        ink, time = "蓝", 0
        ends, costs = [], []
        for job in order:
            new, minutes, due, rate = jobs[job]
            time += minutes + (2 if new != ink else 0)
            ink = new
            ends.append(time)
            costs.append(max(0, time - due) * rate)
        return sum(costs), " ".join(order), ends, costs

    schedules = sorted(calculate(order) for order in permutations(jobs))
    best, sequence, ends, costs = schedules[0]
    assert len(schedules) == 5040 and best < schedules[1][0]
    reference = (folder / "print-queue.criteria.md").read_text(encoding="utf-8")
    assert f"最小罚金为 {best}" in reference and f"第二低为 {schedules[1][0]}" in reference
    assert sequence in reference
    for values in (ends, costs):
        assert "、".join(map(str, values)) in reference
