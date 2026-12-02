"""Verify the report pipeline on synthetic market draws, and the published run when present."""
from datetime import date, timedelta
import math
import os
from pathlib import Path
import sys

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
A0 = ROOT / "reports/r7-wang-zhang-retest/evidence/a0"
sys.path.insert(0, str(A0))

from figures_a0 import render_figures  # noqa: E402
from git_records import build_records  # noqa: E402
from market_a0 import time_analysis  # noqa: E402
from report_a0 import collate, v1_tables, write_tables  # noqa: E402
from run_a0 import AGENTS, R0_SUMMARY, read_json, run, write_json  # noqa: E402


def test_assembled_results_keep_unavailable_metrics_and_both_estimands(tmp_path):
    history = build_records(ROOT)
    r0 = read_json(ROOT / R0_SUMMARY)
    printed = v1_tables(read_json(A0 / "v1_cells.json"))
    rng = np.random.default_rng(14)
    curves, dates = {}, {}
    for setup in ("A", "B", "C"):
        sessions = 72
        benchmark = rng.normal(.0004, .01, sessions)
        agents = (*AGENTS, "lstm") if setup == "C" else AGENTS
        curves[setup] = {agent: benchmark + rng.normal(.0001, .004, (5, sessions)) for agent in agents}
        curves[setup]["1/N"] = benchmark
        dates[setup] = [(date(2019, 1, 2) + timedelta(days=i)).isoformat() for i in range(sessions + 1)]
    market = time_analysis(curves, boot=31, primary_path=tmp_path / "primary.json",
                           v1_sharpe={agent: printed[agent]["sharpe"] for agent in AGENTS})
    summary, readings = collate(r0, history, printed, curves, market)
    write_json(tmp_path / "summary.json", summary)
    write_json(tmp_path / "readings.json", readings)
    write_tables(summary, tmp_path / "tables.md")
    render_figures(summary, history, printed, curves, dates, tmp_path / "figures")

    loaded = read_json(tmp_path / "summary.json")
    assert loaded["A0.4"]["primary"]["family"]["n_tests"] == 15
    assert "difference" in loaded["A0.4"]["secondary"]["seed_mean"]["B"]["ddpg"]
    assert loaded["A0.7"]["one_over_n"]["max_drawdown"] is None
    assert loaded["A0.7"]["basket_100_shares_each"]["sharpe"] is None
    assert next(row for row in readings if row["id"] == "C-70")["reading"] == "erratum confirmed"
    assert "A0.5.power.by_cell.B.ddpg" in (tmp_path / "tables.md").read_text()
    assert len(list((tmp_path / "figures").glob("*.svg"))) == 4


def _compare(expected, actual, *, boot, locked, path=()):
    if isinstance(expected, dict):
        assert actual.keys() == expected.keys(), path
        for key, value in expected.items():
            _compare(value, actual[key], boot=boot, locked=locked, path=(*path, key))
    elif isinstance(expected, list):
        assert len(actual) == len(expected), path
        for i, value in enumerate(expected):
            _compare(value, actual[i], boot=boot, locked=locked, path=(*path, i))
    elif isinstance(expected, float):
        tol = 1e-9
        if not locked and path[0] == "A0.4" and "p" in path and 0 <= expected <= 1:
            tol = max(tol, 3 * math.sqrt(expected * (1 - expected) / boot))
        assert actual == pytest.approx(expected, rel=0, abs=tol), path
    else:
        assert actual == expected, path


@pytest.mark.skipif(os.getenv("A0_FULL") != "1", reason="registered full reproduction requires A0_FULL=1")
def test_reproduce_published_summary(tmp_path):
    if not (A0 / "manifest.json").exists():
        pytest.skip("the registered execution and result commit follow the code PR")
    manifest = read_json(A0 / "manifest.json")
    expected = read_json(A0 / "summary.json")
    actual = run(ROOT, tmp_path, boot=manifest["boot"], seeds=tuple(manifest["seeds"]))
    # Step 1 permits and documents changes in fields A0 doesn't read.
    expected["r0_gate"].pop("noncritical_changes")
    actual["r0_gate"].pop("noncritical_changes")
    _compare(expected, actual, boot=manifest["boot"], locked=np.__version__ == manifest["numpy"])
