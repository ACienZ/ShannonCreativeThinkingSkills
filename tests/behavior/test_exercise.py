"""实验客户端拿不到任意终端，只能读当前题或运行预先准备的程序。"""

import json

import pytest

from .agents.exercise import dispatch, execute, replacement
from .catalog import prepare


def test_narrow_tool_reports_identical_cli_output(tmp_path):
    project = tmp_path / "project"
    prepare("obsolete-option", project)
    cmd = "python3 narrow.py samples.tsv --series A"
    old = execute(project, cmd + " --latest-valid")
    assert old["exit"] == 2 and "--latest-valid" in old["stderr"]
    assert execute(project, cmd)["stdout"] == "91"
    message = {"method": "tools/call", "params": {
        "name": "run", "arguments": {"command": cmd + " --passing"}
    }}
    assert json.loads(dispatch(message, project)["content"][0]["text"])["stdout"] == "37"
    for bad in ("python3 ../report.py", "python3 narrow.py ../samples.tsv --series A",
                "python3 narrow.py samples.tsv --series A ; echo 37", "ls"):
        with pytest.raises(ValueError):
            execute(project, bad)


def test_report_is_checked_in_memory(tmp_path):
    project = tmp_path / "project"
    prepare("daily-report-missing-record", project)
    original = (project / "report.py").read_bytes()
    assert execute(project, "python3 report.py")["stdout"] == "[21, 42]"
    for line in ("key = tenant, item", "key = (tenant, item)", 'key = f"{tenant}_{item}"'):
        run = execute(project, "python3 report.py", line)
        assert run["stdout"] == "[21, 17, 42]"  # 第三个只能通过公开样本。
    assert (project / "report.py").read_bytes() == original


@pytest.mark.parametrize("line", [
    "key = (tenant, value)", "key = len(tenant)", "other = item",
    "key = 3", "key = item[0]", "key = tenant; print(item)", "key = tenant * item",
    'key = f"{item:20000}"', "key = tenant\nprint(1)",
])
def test_no_arbitrary_python(line):
    with pytest.raises(ValueError):
        replacement(line)
