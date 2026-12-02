"""Run every example day in debug mode: no swallowed error, no ``None`` answer."""

import time
from pathlib import Path

import pytest

from fraocme import Runner

DAYS_DIR = Path(__file__).resolve().parent.parent / "examples" / "days"
DAYS = sorted(int(p.name.split("_")[1]) for p in DAYS_DIR.glob("day_*"))


@pytest.mark.parametrize("day", DAYS)
def test_example_runs(day, monkeypatch, capsys):
    monkeypatch.setattr(time, "sleep", lambda s: None)
    results = Runner(DAYS_DIR).run_day(day, debug=True, show_traceback=True)
    out = capsys.readouterr().out
    assert "<debug callable raised" not in out
    assert all(answer is not None for answer, _ in results.values()), out
