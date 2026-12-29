"""Tidy per-run metrics from historical records and the R0 share environment."""

from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path
from typing import Literal, TypedDict

from rl.bench import leaderboard, scoring

R0_EVIDENCE = Path("reports/r0-wang-zhang-2026/evidence")


class RunRow(TypedDict):
    """One stored run, with annualised metrics and fractional returns/drawdowns."""

    source: Literal["historical", "r0"]
    setup: Literal["A", "B", "C"] | None
    task: str
    submission: str
    seed: int
    sharpe: float | None
    annual_return: float | None
    max_drawdown: float | None
    turnover: float | None
    benchmark_sharpe: float | None


def _finite(value: float | None) -> float | None:
    return float(value) if value is not None and math.isfinite(value) else None


def _row(source, setup, task, submission, run, benchmark, ppy) -> RunRow:
    metrics = scoring.metrics(leaderboard._returns(run["equity"]), ppy, turnover=run.get("turnover"))
    return RunRow(
        source=source, setup=setup, task=task, submission=submission, seed=run["seed"],
        sharpe=_finite(metrics["sharpe"]), annual_return=_finite(metrics["cagr"]),
        max_drawdown=_finite(metrics["max_drawdown"]), turnover=_finite(metrics.get("turnover")),
        benchmark_sharpe=_finite(scoring.annualised_sharpe(leaderboard._returns(benchmark), ppy)),
    )


def build(root="leaderboard", *, task=None, submission=None, evidence_root=R0_EVIDENCE) -> list[RunRow]:
    """All stored historical runs (including retired/demo), then R0 A/B if available.

    R0 C labels the historical ``paper-2021`` records once, without duplicating
    them. A/B use the run identities in ``paper-2021-share-env.json`` and score
    its companion equity curves, as the R0 evidence analysis does. The R0
    files are optional in installations without the repository's reports.
    Ordering is by (source, setup, task, submission, numeric seed).
    """
    rows = []
    for record in leaderboard.load_records(root):
        if record["track"] != "historical":
            continue
        if task not in (None, record["task"]) or submission not in (None, record["submission"]):
            continue
        for run in record["runs"]:
            rows.append(_row(
                "historical", "C" if record["task"] == "paper-2021" else None,
                record["task"], record["submission"], run, record["benchmark"]["equity"], record["periods_per_year"],
            ))
    evidence_root = Path(evidence_root)
    share = evidence_root / "paper-2021-share-env.json"
    if task in (None, "paper-2021") and share.exists():
        data = json.loads(share.read_text())
        curves = json.loads((evidence_root / "paper-2021-share-env-equity.json").read_text())
        runs = {(r["turbulence_rule"], r["agent"], r["seed"]): r for r in curves["runs"]}
        for run in data["runs"]:
            if submission not in (None, run["agent"]):
                continue
            curve = runs[run["turbulence_rule"], run["agent"], run["seed"]]
            rows.append(_row(
                "r0", "A" if run["turbulence_rule"] else "B", "paper-2021", run["agent"],
                curve, curves["equal_weight_buy_and_hold"], 252,
            ))
    return sorted(rows, key=lambda r: (r["source"], r["setup"] or "", r["task"], r["submission"], r["seed"]))


def _cmd_runs(options) -> int:
    rows = build(options.out_root, task=options.task, submission=options.submission)
    if options.format == "json":
        print(json.dumps(rows, indent=2, allow_nan=False))
    else:
        writer = csv.DictWriter(sys.stdout, fieldnames=list(RunRow.__annotations__))
        writer.writeheader()
        writer.writerows(rows)
    return 0


def add_cli(subparsers, common) -> None:
    """Register the read-only per-run query."""
    parser = subparsers.add_parser("runs", parents=[common], help="query stored historical and R0 per-run metrics")
    parser.add_argument("--task", help="only this task id")
    parser.add_argument("--submission", help="only this submission id")
    parser.add_argument("--format", choices=("csv", "json"), default="csv")
    parser.set_defaults(handler=_cmd_runs)
