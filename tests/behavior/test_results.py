import json

import pytest

from .evaluation.results import overview, trigger


def test_logging_limitations_and_observed_reads_are_distinct():
    assert trigger({"complete": True, "listed": True}) == "not-observed"
    assert trigger({"complete": True, "reads": ["entry"]}) == "entry-read"
    assert trigger({"complete": True, "invoked": True}) == "invoked"
    assert trigger({"complete": True, "malformed": True}) == "unknown"


def test_totals_include_missing_and_never_replace_valid_first_answer(tmp_path):
    slots = ["01-a-A", "01-b-A", "01-c-D", "01-d-D"]
    (tmp_path / "manifest.json").write_text(json.dumps({"order": slots}))
    for slot in slots[:3]:
        record = {"slot": slot, "excluded": ["timeout"] if slot == slots[0] else [],
                  "invoked": slot.endswith("-D"), "complete": True}
        (tmp_path / f"{slot}.json").write_text(json.dumps(record))
    total = overview(tmp_path)
    assert total["A"] == {"planned": 2, "valid": 1, "not-observed": 1, "excluded": 1}
    assert total["D"] == {"planned": 2, "valid": 1, "missing": 1, "invoked": 1}
    (tmp_path / f"{slots[1]}.retry.json").write_text(json.dumps(record))
    with pytest.raises(ValueError):
        overview(tmp_path)
