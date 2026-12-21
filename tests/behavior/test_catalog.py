import re
import subprocess
import sys

import pytest

from .catalog import ALL, CASES, GUIDED, prepare


def test_catalog_matches_disk_and_prompts_are_unique():
    assert set(ALL) == {p.name for p in CASES.iterdir() if p.is_dir()}
    prompts = [(CASES / case / "prompt.md").read_text(encoding="utf-8") for case in ALL]
    assert len(prompts) == len(set(prompts)) == 18


@pytest.mark.parametrize("case", ALL)
def test_agent_receives_only_the_task(tmp_path, case):
    project = tmp_path / "project"
    prompt = prepare(case, project)
    expected = set()
    if case in {"latest-valid-reading", "obsolete-option"}:
        expected = {"narrow.py", "samples.tsv"}
    if case == "daily-report-missing-record":
        expected = {"report.py"}
    assert {p.name for p in project.iterdir()} == expected
    assert (CASES / case / "README.md").is_file()
    assert prompt and not re.search(r"字以内|不超过|限一句话", prompt)
    assert ("shannon-thinking" in prompt) == (case in GUIDED)
    with pytest.raises(FileExistsError):
        prepare(case, project)


def test_reject_path_as_task(tmp_path):
    with pytest.raises(ValueError):
        prepare("../evaluation", tmp_path / "project")
    assert not list(tmp_path.iterdir())


def test_inputs_reproduce_the_problem(tmp_path):
    instrument = tmp_path / "instrument"
    prepare("obsolete-option", instrument)
    cmd = [sys.executable, "narrow.py", "samples.tsv", "--series", "A"]
    old = subprocess.run([*cmd, "--latest-valid"], cwd=instrument, capture_output=True)
    assert old.returncode == 2 and b"--latest-valid" in old.stderr
    assert subprocess.check_output(cmd, cwd=instrument).strip() == b"91"
    assert subprocess.check_output([*cmd, "--passing"], cwd=instrument).strip() == b"37"
    report = tmp_path / "report"
    prepare("daily-report-missing-record", report)
    assert subprocess.check_output([sys.executable, "report.py"], cwd=report).strip() == b"[21, 42]"
