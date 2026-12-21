"""用最小模拟事件测试证据提取，CI 不会登录客户端。"""

import json

from .agents.evidence import extract, redact


def lines(*rows):
    return "\n".join(json.dumps(row) for row in rows)


def test_listing_and_claim_are_not_actual_invocations():
    data = lines(
        {"type": "system", "subtype": "init", "skills": ["shannon-thinking"]},
        {"type": "assistant", "message": {"content": [
            {"type": "thinking", "thinking": "PRIVATE"},
            {"type": "text", "text": "# Shannon thinking"},
        ]}},
        {"type": "result", "is_error": False, "result": "I used shannon-thinking."},
    )
    log = extract("claude", data)
    assert log["listed"] and not log["invoked"] and not log["reads"]
    assert "PRIVATE" not in json.dumps(log)
    assert not log["malformed"]


def test_failure_does_not_count_as_a_skill_invocation():
    request = {"type": "assistant", "message": {"content": [{
        "type": "tool_use", "name": "Skill", "id": "1", "input": {"skill": "shannon-thinking"},
    }]}}
    result = {"type": "user", "message": {"content": [{
        "type": "tool_result", "tool_use_id": "1", "is_error": True,
    }]}}
    assert extract("claude", lines(request))["malformed"]
    denied = extract("claude", lines(request, result))
    assert denied["requested"] and not denied["invoked"]
    result["message"]["content"][0]["is_error"] = False
    body = {"type": "user", "message": {"content": [{"type": "text", "text": "# Shannon thinking"}]}}
    log = extract("claude", lines(request, result, body))
    assert log["invoked"] and log["reads"] == ["entry"]


def test_agy_size_must_match_project_file(tmp_path):
    path = tmp_path / ".agents/skills/shannon-thinking/SKILL.md"
    path.parent.mkdir(parents=True)
    path.write_bytes(b"a\nb\n")
    step = {"state": "DONE", "tool_name": "read_file",
            "tool_info": {"parameters": {"Path": str(path)}, "output": "2 lines, 4 bytes"}}
    data = lines({"event": "step_update", "step_update": step})
    assert extract("agy", data, tmp_path)["reads"] == ["entry"]
    path.write_bytes(b"a\n")
    assert not extract("agy", data, tmp_path)["reads"]


def test_codex_requires_actual_output_and_drops_intermediate_text():
    data = lines(
        {"type": "item.completed", "item": {"type": "agent_message", "phase": "commentary",
                                            "text": "PRIVATE"}},
        {"type": "item.completed", "item": {"type": "command_execution", "exit_code": 0,
                                            "command": "cat SKILL.md",
                                            "aggregated_output": "# Shannon thinking\nPRIVATE"}},
        {"type": "item.completed", "item": {"type": "agent_message", "text": "ok"}},
        {"type": "turn.completed", "usage": {"output_tokens": 10}},
    )
    log = extract("codex", data)
    assert log["reads"] == ["entry"] and log["answer"] == "ok"
    assert log["tokens"] == {"output_tokens": 10}
    assert "PRIVATE" not in json.dumps(log)
    assert extract("codex", data + "\ntruncated")["malformed"]


def test_scrubs_paths_and_keys():
    value = redact("/Users/example/a /home/someone/b /private/tmp/trial-123/work sk-0123456789abc")
    assert value == "~/a ~/b <temp>/work <redacted>"
