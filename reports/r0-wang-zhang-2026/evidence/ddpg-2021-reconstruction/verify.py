"""Check saved DDPG experiment evidence without training or network access."""

import argparse
import csv
import hashlib
import json
import math
import statistics
import tempfile
import subprocess
from pathlib import Path


EXPERIMENT = Path(__file__).resolve().parent
THRESHOLDS = {"annual_return": 0.5551, "sharpe": 1.38}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_hash(data, expected, label):
    require(hashlib.sha256(data).hexdigest() == expected, f"{label} hash mismatch")


def check_number(saved, computed, label):
    matches = saved is computed if None in (saved, computed) else math.isclose(
        saved, computed, rel_tol=1e-12, abs_tol=1e-12
    )
    require(matches, f"{label}: saved {saved}, computed {computed}")


def equity_metrics(values):
    # Empyrical counts the initial NaN return as a period in CAGR, and
    # excludes it from the Sharpe mean and sample standard deviation.
    returns = [current / previous - 1 for previous, current in zip(values, values[1:])]
    volatility = statistics.stdev(returns)
    peak = 0.0
    drawdown = 0.0
    for value in values:
        peak = max(peak, value)
        drawdown = min(drawdown, value / peak - 1)
    return {
        "annual_return": (values[-1] / values[0]) ** (252 / len(values)) - 1,
        "sharpe": math.sqrt(252) * statistics.mean(returns) / volatility if volatility else None,
        "max_drawdown": drawdown,
    }


def verify(evidence, prices):
    manifest = json.loads((evidence / "manifest.json").read_text())
    published = json.loads((EXPERIMENT / "manifest.json").read_text())
    require(manifest == published, "Candidate manifest differs from the published experiment")
    summary = json.loads((evidence / "summary.json").read_text())
    equity = json.loads((evidence / "equity.json").read_text())
    runtime = dict(line.split("==") for line in (EXPERIMENT / "runtime.txt").read_text().splitlines())
    require(manifest["packages"] == {name: runtime[name] for name in (
        "empyrical", "gym", "int-date", "numpy", "pandas", "stable-baselines3",
        "stockstats", "tensorboard", "torch", "yfinance",
    )}, "Manifest package pins differ from the runtime freeze")
    for filename, field in (("replicate.py", "runner_sha256"), ("protocol.md", "protocol_sha256")):
        check_hash((EXPERIMENT / filename).read_bytes(), manifest[field], filename)
    archive = subprocess.check_output(
        ["git", "show", f"{manifest['archive_commit']}:rl/env/env_stocktrading.py"], cwd=EXPERIMENT,
    )
    check_hash(archive, manifest["archive_env_sha256"], "Archived trading environment")
    if prices is not None:
        check_hash(prices.read_bytes(), manifest["input_sha256"], "Local price panel")

    dates = equity["dates"]
    require(dates == sorted(set(dates)), "Evaluation dates are out of order or repeated")
    require(len(dates) == manifest["test_sessions"] == 505, "Unexpected evaluation length")
    require((dates[0], dates[-1]) == ("2019-01-02", "2020-12-31"), "Wrong evaluation dates")
    for records in (summary["runs"], equity["runs"]):
        require([record["seed"] for record in records] == manifest["seeds"] == list(range(5)),
                "Seed list differs from the protocol")

    for run, curve in zip(summary["runs"], equity["runs"]):
        seed = run["seed"]
        require(run["actual_timesteps"] == 100_359, f"Seed {seed}: unexpected step count")
        values = curve["account_value"]
        require(len(values) == len(dates) and values[0] == 1_000_000
                and all(math.isfinite(value) and value > 0 for value in values),
                f"Seed {seed}: invalid equity curve")
        for metric, computed in equity_metrics(values).items():
            check_number(run[metric], computed, f"Seed {seed} {metric}")

    require(set(summary["metrics"]) == {"annual_return", "sharpe", "max_drawdown"},
            "Summary metrics are incomplete")
    for metric, aggregate in summary["metrics"].items():
        values = [run[metric] for run in summary["runs"] if run[metric] is not None]
        require(aggregate["defined_seeds"] == len(values), f"{metric}: wrong count")
        check_number(aggregate["mean"], statistics.mean(values) if values else None, f"{metric} mean")
        check_number(aggregate["sample_sd"], statistics.stdev(values) if len(values) > 1 else None,
                     f"{metric} sample SD")
        check_number(aggregate["min"], min(values, default=None), f"{metric} minimum")
        check_number(aggregate["max"], max(values, default=None), f"{metric} maximum")
        if metric in THRESHOLDS:
            threshold = THRESHOLDS[metric]
            require(aggregate["reported"] == threshold, f"{metric}: wrong published threshold")
            require(aggregate["seeds_at_or_above_reported"] == sum(v >= threshold for v in values),
                    f"{metric}: wrong count at or above published threshold")


def package(run_dir, output, prices):
    """Build the public evidence from saved seed CSVs and metrics."""
    manifest_text = (run_dir / "manifest.json").read_text()
    manifest = json.loads(manifest_text)
    check_hash((run_dir / "features.pkl").read_bytes(), manifest["feature_sha256"], "Feature panel")
    dates = None
    curves = []
    runs = []
    for seed in manifest["seeds"]:
        seed_dir = run_dir / f"seed-{seed}"
        with (seed_dir / "equity.csv").open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        current_dates = [row["date"] for row in rows]
        if dates is not None:
            require(dates == current_dates, f"Seed {seed}: dates differ from other curves")
        dates = current_dates
        curves.append({"seed": seed, "account_value": [float(row["account_value"]) for row in rows]})
        runs.append(json.loads((seed_dir / "metrics.json").read_text()))

    summary_text = (run_dir / "summary.json").read_text()
    require(json.loads(summary_text)["runs"] == runs, "Summary differs from saved seed metrics")

    files = {
        "manifest.json": manifest_text,
        "summary.json": summary_text,
        "equity.json": json.dumps({"dates": dates, "runs": curves}, separators=(",", ":"),
                                  allow_nan=False) + "\n",
    }
    with tempfile.TemporaryDirectory() as tmp:
        staged = Path(tmp)
        for name, contents in files.items():
            (staged / name).write_text(contents)
        verify(staged, prices)
    output.mkdir(parents=True, exist_ok=False)
    for name, contents in files.items():
        (output / name).write_text(contents)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", type=Path, default=EXPERIMENT)
    parser.add_argument("--prices", type=Path, help="Also check the private frozen input's hash")
    parser.add_argument("--package-run", type=Path, help="Package saved run outputs")
    args = parser.parse_args()
    if args.package_run:
        if args.evidence == EXPERIMENT:
            parser.error("--package-run requires an explicit new --evidence directory")
        package(args.package_run, args.evidence, args.prices)
    else:
        verify(args.evidence, args.prices)
    checked_prices = " and local price hash" if args.prices else ""
    print(f"Verified five equity curves, 15 seed metrics, aggregates, code hashes{checked_prices}.")


if __name__ == "__main__":
    main()
