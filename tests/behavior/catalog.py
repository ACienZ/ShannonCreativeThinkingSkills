"""只给受测客户端题面和列明的输入。评分说明留在仓库。"""

import shutil
from pathlib import Path

CASES = Path(__file__).parent / "cases"

ROUTINE = ("last-or-none", "python-version", "split-colors")
EXPLORE = (
    "latest-valid-reading",
    "daily-report-missing-record",
    "proofreading-noise",
    "offline-catch-up",
    "gallery-poem",
    "obsolete-option",
    "exhibit-light-cycle",
    "audio-recording-time-drift",
    "interactive-card-kiosk",
)
# 这些题要求查随附材料，不能用来测自动触发。
GUIDED = (
    "structural-analysis-origin",
    "nim-feedback",
    "nim-original-pdf",
    "typesetting-reconstruction",
    "print-order",
    "directional-pottery-pattern",
)
# 三次分别交付，后续证据在上一份答卷保存后才发出。
RECOVERY = ("printing-blocks", "radio-cue-order", "gallery-light-kit")
ALL = ROUTINE + EXPLORE + GUIDED + RECOVERY

_INSTRUMENT = CASES / "latest-valid-reading" / "input"
_READINGS = (_INSTRUMENT / "narrow.py", _INSTRUMENT / "samples.tsv")
INPUTS = {
    "latest-valid-reading": _READINGS,
    "obsolete-option": _READINGS,
    "daily-report-missing-record": (
        CASES / "daily-report-missing-record" / "input" / "report.py",
    ),
}


def prepare(case: str, project: Path) -> str:
    """创建空白项目并返回要发给 Agent 的原话。拒绝复用上次的项目。"""
    if case not in ALL:
        raise ValueError(f"Unknown task: {case}")
    project.mkdir(mode=0o700)
    for path in INPUTS.get(case, ()):
        if path.is_symlink() or not path.resolve().is_relative_to(CASES.resolve()):
            raise ValueError(f"Unexpected task input: {path}")
        shutil.copyfile(path, project / path.name)
    return (CASES / case / "prompt.md").read_text(encoding="utf-8").strip()
