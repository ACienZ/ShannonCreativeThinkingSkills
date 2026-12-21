"""把客观验收需要的内容与触发、客户端、分组信息分开。

批改时先看不带组名的答案，再复核运行记录。映射表只保存在本机。
"""

import argparse
import json
import random
import re
from pathlib import Path

from .results import attempts


def make_packets(folder: Path) -> None:
    out = folder / "review"
    # 不覆盖已有批改顺序，防止人工复核记录与题号错位。
    rows = list(attempts(folder))
    if any(row is None for _, row in rows):
        raise ValueError("Complete the scheduled batch before masking groups")
    out.mkdir(mode=0o700)
    random.SystemRandom().shuffle(rows)
    key = {}
    for index, (slot, row) in enumerate(rows, 1):
        if row["excluded"]:
            continue
        task = slot.split("-", 1)[1].rsplit("-", 1)[0]
        identifier = f"answer-{index:04d}"
        key[identifier] = slot
        contents = {
            "case": task,
            "answer": re.sub(r"(?i)shannon-thinking|claude|gemini|codex", "[masked]", row["answer"]),
            "events": row["events"], "runs": row["runs"],
        }
        (out / f"{identifier}.json").write_text(
            json.dumps(contents, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    (folder / "review-key.json").write_text(json.dumps(key, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    make_packets(parser.parse_args().folder)
