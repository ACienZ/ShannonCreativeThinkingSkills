"""用一份本地 Markdown 筛选新题并评估 Shannon Thinking。默认只预览。"""

import argparse
import json
import re
import subprocess
from datetime import datetime
from fcntl import LOCK_EX, LOCK_NB, flock
from pathlib import Path

from tests.behavior.run import save

from .client import invoke
from .experiment import evaluate
from .plan import CONFIG, QUESTION, RUNS, environment, order, prepare, preview, validate
from .report import answers, conclusion, report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", type=Path, nargs="?", help="题目，默认 tests/skill_eval/question.md")
    parser.add_argument("--config", type=Path, help="使用另一份 TOML 配置")
    parser.add_argument("--criteria", type=Path, help="只供评审参考的独立 Markdown")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--run", action="store_true", help="启动真实客户端，自动分配新批次")
    action.add_argument("--resume", metavar="ID", help="从批次快照继续，失败会话最多补一次")
    action.add_argument("--report", metavar="ID", help="仅从本地记录重新生成报告")
    args = parser.parse_args(argv)
    name = args.resume if args.resume is not None else args.report
    try:
        if name is not None:
            if args.question or args.config or args.criteria:
                parser.error("继续或复算时使用原批次快照，不接受新输入")
            if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", name):
                parser.error("批次 ID 无效")
        else:
            if not args.question and not QUESTION.exists():
                QUESTION.touch(mode=0o600, exist_ok=False)
            plan = prepare(args.question or QUESTION, args.criteria, args.config or CONFIG)
            print(preview(plan), flush=True)
            if not args.run:
                print("仅预览，未启动模型。加 --run 执行。")
                return 0
            name = datetime.now().strftime("%Y%m%d-%H%M%S-%f")

        folder = RUNS / name
        path = folder / "manifest.json"
        output = folder / "report.md"
        visible = folder / "answers.md"
        if any(p.is_symlink() for p in (RUNS, folder, path, output, visible)):
            parser.error("批次文件和目录不能是符号链接")
        if args.run:
            plan["environment"] = environment(plan["config"])
            folder.mkdir(mode=0o700, parents=True)
            save(path, plan)
        # 两个终端同时恢复同一批次时，不能为同一份答卷重复付费。
        with path.open(encoding="utf-8") as manifest:
            try:
                flock(manifest, LOCK_EX | LOCK_NB)
            except BlockingIOError:
                parser.error("批次正在运行，请勿重复启动")
            plan = json.load(manifest)
            if order(validate(plan["config"])) != plan["order"]:
                parser.error("批次顺序与保存的配置不一致")
            if args.resume and environment(plan["config"]) != plan["environment"]:
                parser.error("客户端版本、Skill 或运行程序已变化，请使用原环境或另开批次")
            print(f"批次 {name}", flush=True)
            results = evaluate(folder, plan, None if args.report else invoke)
            visible.write_text(answers(plan, results), encoding="utf-8")
            output.write_text(report(plan, results), encoding="utf-8")
        print(conclusion(results, plan["config"]["mode"]))
        print(f"报告 {output}")
        if results.state == "incomplete":
            print(f"可恢复的中断最多补一次　uv run --locked python -m tests.skill_eval --resume {name}")
            return 1
        return 0
    except KeyboardInterrupt:
        print(f"已中断，恢复批次请使用 --resume {name}")
        return 130
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
