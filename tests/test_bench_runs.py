import csv
import io
import json
import math
from collections import Counter
from pathlib import Path

import pytest

from rl.bench import cli, leaderboard, scoring
from rl.bench.runs import R0_EVIDENCE, RunRow, build
from test_bench_fees import BENCH_RETURNS, _equity, _record, _write

ROOT = Path(__file__).resolve().parents[1]


def test_historical_runs_use_stored_equity_own_benchmark_and_annualised_turnover(tmp_path):
    record = _record("a2c", "A2C", "rl", 0.001)
    record["benchmark"]["equity"] = _equity(BENCH_RETURNS + 0.002)
    record["runs"] = [{**record["runs"][0], "seed": seed} for seed in (10, 2)]
    paper = _record("a2c", "A2C", "rl", 0.0, task="paper-2021")
    paper["runs"][0].pop("turnover")
    _write(tmp_path, record, paper,
           _record("ignored", "Live", "rl", 0.0, track="live"),
           _record("ignored", "Ledger", "rl", 0.0, track="ledger"))
    rows = build(tmp_path, evidence_root=tmp_path)
    assert [(r["source"], r["setup"], r["task"], r["seed"]) for r in rows] == [
        ("historical", None, "us-sectors", 2), ("historical", None, "us-sectors", 10),
        ("historical", "C", "paper-2021", 0),
    ]
    expected = scoring.metrics(leaderboard._returns(record["runs"][0]["equity"]), 252,
                               turnover=record["runs"][0]["turnover"])
    row = rows[0]
    for column, metric in (("sharpe", "sharpe"), ("annual_return", "cagr"),
                           ("max_drawdown", "max_drawdown"), ("turnover", "turnover")):
        assert row[column] == pytest.approx(expected[metric])
    assert row["turnover"] == pytest.approx(25.2)
    assert row["benchmark_sharpe"] == pytest.approx(
        scoring.annualised_sharpe(leaderboard._returns(record["benchmark"]["equity"]), 252))
    assert rows[-1]["turnover"] is None
    assert build(tmp_path, task="paper-2021", submission="a2c", evidence_root=tmp_path) == rows[-1:]
    assert build(tmp_path, submission="missing", evidence_root=tmp_path) == []


@pytest.fixture(scope="module")
def stored_rows():
    return build(ROOT / "leaderboard")


def test_stored_rows_match_the_typed_row_and_draft_2020_12_schema(stored_rows):
    # jsonschema is not a dependency: check every row directly against the schema's properties.
    schema = json.loads((ROOT / "docs/schemas/bench-run.schema.json").read_text())
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert schema["type"] == "object" and schema["additionalProperties"] is False
    assert set(schema["required"]) == set(schema["properties"]) == set(RunRow.__annotations__)
    types = {"string": (str,), "integer": (int,), "number": (float, int), "null": (type(None),)}
    for row in stored_rows:
        assert set(row) == set(schema["required"])
        for key, prop in schema["properties"].items():
            allowed = prop["type"] if isinstance(prop["type"], list) else [prop["type"]]
            assert any(type(row[key]) in types[t] for t in allowed), (key, row[key])
            if "enum" in prop:
                assert row[key] in prop["enum"]
            if isinstance(row[key], float):
                assert math.isfinite(row[key])
    assert all(r["setup"] is None for r in stored_rows if r["task"] != "paper-2021")
    cash = [r for r in stored_rows if r["submission"] == "cash"]
    assert cash and all(r["sharpe"] is None for r in cash)
    historical = [r for r in leaderboard.load_records(ROOT / "leaderboard") if r["track"] == "historical"]
    assert len([r for r in stored_rows if r["source"] == "historical"]) == sum(len(r["runs"]) for r in historical)
    assert len({(r["source"], r["setup"], r["task"], r["submission"], r["seed"]) for r in stored_rows}) == len(stored_rows)
    assert stored_rows == sorted(stored_rows, key=lambda r: (
        r["source"], r["setup"] or "", r["task"], r["submission"], r["seed"]))


def test_r0_a_and_b_have_50_runs_matching_the_summary_and_published_tables(stored_rows):
    rows = [r for r in stored_rows if r["source"] == "r0"]
    assert Counter(r["setup"] for r in rows) == {"A": 25, "B": 25}
    reference = json.loads((R0_EVIDENCE / "paper-2021-share-env.json").read_text())
    by_key = {(r["setup"], r["submission"], r["seed"]): r for r in rows}
    for run in reference["runs"]:
        row = by_key["A" if run["turbulence_rule"] else "B", run["agent"], run["seed"]]
        assert row["task"] == "paper-2021" and row["turnover"] is None
        assert row["sharpe"] == pytest.approx(run["sharpe"], abs=0.00051)
        assert row["annual_return"] == pytest.approx(run["annual_return"], abs=0.000051)
        assert row["max_drawdown"] == pytest.approx(run["max_drawdown"], abs=0.000051)
        assert row["benchmark_sharpe"] == pytest.approx(reference["equal_weight_buy_and_hold"]["sharpe"], abs=0.00051)
    tables = (R0_EVIDENCE / "tables.md").read_text()
    setups = {"A": "Share env + turbulence rule", "B": "Share env, no rule", "C": "Benchmark `paper-2021`"}
    for column, heading, divisor, tolerance in (
        ("sharpe", "Per-seed Sharpe ratio", 1, 0.0051),
        ("annual_return", "Per-seed annual return", 100, 0.0006),
    ):
        table = tables.split("### " + heading + "\n", 1)[1].split("### ", 1)[0]
        for setup, label in setups.items():
            for agent in ("a2c", "ddpg", "ppo", "sac", "td3"):
                group = sorted((r for r in stored_rows if r["setup"] == setup and r["submission"] == agent),
                               key=lambda r: r["seed"])
                line = next(line for line in table.splitlines() if line.startswith(f"| {label} | {agent.upper()} |"))
                expected = [float(cell.strip().rstrip("%")) / divisor for cell in line.split("|")[3:-1]]
                assert [r[column] for r in group] == pytest.approx(expected, abs=tolerance)
    # The table also records how many seeds clear their setup's benchmark.
    table = tables.split("### Sharpe against 1/N,", 1)[1].split("### ", 1)[0]
    for setup, label in setups.items():
        for agent in ("a2c", "ddpg", "ppo", "sac", "td3"):
            group = [r for r in stored_rows if r["setup"] == setup and r["submission"] == agent]
            line = next(line for line in table.splitlines() if line.startswith(f"| {label} | {agent.upper()} |"))
            assert sum(r["sharpe"] > r["benchmark_sharpe"] for r in group) == int(line.split("|")[-2].split("/")[0])


def test_runs_cli_filters_and_writes_json_and_csv(capsys, stored_rows):
    args = ["runs", "--out-root", str(ROOT / "leaderboard"), "--task", "paper-2021", "--submission", "ddpg"]
    assert cli.main([*args, "--format", "json"]) == 0
    expected = [r for r in stored_rows if r["task"] == "paper-2021" and r["submission"] == "ddpg"]
    assert len(expected) == 15
    assert json.loads(capsys.readouterr().out) == expected
    assert cli.main(args) == 0  # CSV is the default; nulls are empty fields.
    output = capsys.readouterr().out
    assert output.splitlines()[0].split(",") == list(RunRow.__annotations__)
    rows = list(csv.DictReader(io.StringIO(output)))
    assert len(rows) == 15 and rows[-1]["turnover"] == ""
    assert float(rows[0]["annual_return"]) == expected[0]["annual_return"]
    assert cli.main(["runs", "--task", "missing", "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out) == []
