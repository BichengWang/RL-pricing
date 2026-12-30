"""DDPG runs over fill x fee x hyperparameters. See protocol.md.

Run with the archived `rl` package on PYTHONPATH and the December runtime (../ddpg-2021-reconstruction/runtime.txt):

    python run.py WORK prepare
    python run.py WORK train CELL SEED [--smoke]
    python run.py WORK summarize RESULTS.json
"""

import argparse
import hashlib
import importlib.util
import itertools
import json
import math
import platform
import statistics
from importlib.metadata import version
from pathlib import Path

import pandas as pd

FILL_RUNNER = Path(__file__).resolve().parent.parent / "ddpg-fill-timing" / "run.py"
spec = importlib.util.spec_from_file_location("fill_timing", FILL_RUNNER)
fill_timing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fill_timing)
replicate = fill_timing.replicate

FACTORS = {"fill": ("close", "open"), "fee": ("fee", "free"), "hyperparameters": ("tuned", "default")}  # archived level first
CELLS = ["-".join(levels) for levels in itertools.product(*FACTORS.values())]
ARCHIVED = CELLS[0]
SEEDS = {cell: range(20 if cell == ARCHIVED else 5) for cell in CELLS}
DEFAULTS = {"batch_size": 100, "buffer_size": 1_000_000, "learning_rate": 0.001}
EARLIER = {"2026-12-02": 0.2320, "2026-12-29": 0.2921}  # mean return of seeds 0-4 in the archived cell


def configure(work, cell):
    """Set the archived runner's fill, fee and learner settings for one cell."""
    fill, fee, hyperparameters = cell.split("-")
    if fill == "open":
        fills = pd.read_csv(work / "fills.csv", float_precision="round_trip")
        fill_timing.NextOpenEnv.fills = fills.set_index(["date", "tic"])["fill"]
        base = fill_timing.NextOpenEnv
    else:
        base = replicate.StockTradingEnv
    if fee == "free":
        class Env(base):
            def __init__(self, df, **params):
                super().__init__(df, **{**params, "buy_cost_pct": 0.0, "sell_cost_pct": 0.0})
    else:
        Env = base
    replicate.StockTradingEnv = Env
    if hyperparameters == "default":
        class Agent(replicate.DRLAgent):
            def get_model(self, name, model_kwargs):
                return super().get_model(name, model_kwargs={**model_kwargs, **DEFAULTS})
        replicate.DRLAgent = Agent


def prepare(work):
    fill_timing.download(work)
    replicate.prepare(work / "prices.csv", work / "panel", "refreshed Yahoo")


def train(work, cell, seed, smoke):
    if seed not in SEEDS[cell]:
        raise ValueError(f"Seed {seed} is not registered for {cell}")
    configure(work, cell)
    if smoke:
        replicate.TIMESTEPS = 1  # the archived collector finishes the episode
    output = work / cell
    output.mkdir(exist_ok=True)
    for name in ("features.pkl", "manifest.json"):
        if not (output / name).exists():
            (output / name).symlink_to(work.resolve() / "panel" / name)
    replicate.train_seed(output, seed)
    (output / f"seed-{seed}" / "platform.json").write_text(json.dumps({"platform": platform.platform(), "torch": version("torch")}) + "\n")


def interval(values):
    """95% prediction interval for one more run."""
    from scipy.stats import t

    mean, half = statistics.mean(values), float(t.ppf(0.975, len(values) - 1)) * statistics.stdev(values) * math.sqrt(1 + 1 / len(values))
    return [mean - half, mean + half]


def analyze(runs):
    """The protocol's five measures from {cell: [metrics of seeds 0, 1, ...]}."""
    effects = {}
    for position, factor in enumerate(FACTORS):
        archived = [cell for cell in CELLS if cell.split("-")[position] == FACTORS[factor][0]]
        other = [cell for cell in CELLS if cell not in archived]
        effects[factor] = {}
        for metric in fill_timing.METRICS:
            by_seed = [statistics.mean(runs[c][s][metric] for c in other) - statistics.mean(runs[c][s][metric] for c in archived) for s in range(5)]
            effects[factor][metric] = {"by_seed": by_seed, "mean": statistics.mean(by_seed), "sample_sd": statistics.stdev(by_seed),
                                       "positive": sum(value > 0 for value in by_seed)}
    cells = {cell: {metric: replicate.statistics_for([run[metric] for run in rows[:5]]) for metric in fill_timing.METRICS} for cell, rows in runs.items()}
    reached = {cell: {metric: sum(run[metric] >= target for run in rows) for metric, target in replicate.REPORTED.items()} for cell, rows in runs.items()}
    archived = {metric: [run[metric] for run in runs[ARCHIVED]] for metric in replicate.REPORTED}
    means = [*EARLIER.values(), cells[ARCHIVED]["annual_return"]["mean"]]
    largest = max(effects, key=lambda factor: abs(effects[factor]["annual_return"]["mean"]))
    effect = effects[largest]["annual_return"]
    return {
        "main_effects": effects, "cells": cells, "runs_reaching_the_claim": reached,
        "one_new_run": {metric: {"interval95": interval(values), "mean": statistics.mean(values), "runs": len(values),
                                 "claim_inside": interval(values)[0] <= replicate.REPORTED[metric] <= interval(values)[1]}
                        for metric, values in archived.items()},
        "largest_effect": {"factor": largest, "same_sign_on_all_seeds": effect["positive"] in (0, 5),
                           "exceeds_drift": abs(effect["mean"]) > max(means) - min(means)},
        "drift": {**EARLIER, "this_study": means[-1]},
    }


def summarize(work, output):
    runs, equity, platforms, dates = {}, {}, set(), None
    for cell in CELLS:
        runs[cell], equity[cell] = [], []
        for seed in SEEDS[cell]:
            folder = work / cell / f"seed-{seed}"
            run = json.loads((folder / "metrics.json").read_text())
            if run["seed"] != seed or run["actual_timesteps"] < 100_000 or None in run.values():
                raise ValueError(f"Incomplete result for {cell} seed {seed}")
            curve = pd.read_csv(folder / "equity.csv")
            dates = dates or list(curve.date)
            if list(curve.date) != dates:
                raise ValueError(f"Dates differ for {cell} seed {seed}")
            runs[cell].append(run)
            equity[cell].append(list(curve.account_value))
            platforms.add((folder / "platform.json").read_text().strip())
    manifest = json.loads((work / "panel" / "manifest.json").read_text())
    manifest["run_platforms"] = sorted(platforms)
    here = Path(__file__)
    for name, path in (("factor_runner_sha256", here), ("factor_protocol_sha256", here.with_name("protocol.md")), ("fill_runner_sha256", FILL_RUNNER)):
        manifest[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    result = {"manifest": manifest, **analyze(runs), "runs": runs, "dates": dates, "equity": equity}
    output.write_text(json.dumps(result, allow_nan=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("work", type=Path)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("prepare")
    command = modes.add_parser("train")
    command.add_argument("cell", choices=CELLS)
    command.add_argument("seed", type=int)
    command.add_argument("--smoke", action="store_true", help="one training episode, to test the code")
    modes.add_parser("summarize").add_argument("output", type=Path)
    args = parser.parse_args()
    if args.mode == "prepare":
        prepare(args.work)
    elif args.mode == "train":
        train(args.work, args.cell, args.seed, args.smoke)
    else:
        summarize(args.work, args.output)


if __name__ == "__main__":
    main()
