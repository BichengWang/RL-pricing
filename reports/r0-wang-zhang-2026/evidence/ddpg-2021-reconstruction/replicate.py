"""Run the archived trained-once DDPG arm on a frozen price panel."""

import argparse
import hashlib
import json
import platform
import statistics
import sys
from importlib.metadata import version
from pathlib import Path

import empyrical
import numpy as np
import pandas as pd
import torch

from rl.config import config
from rl.env.env_stocktrading import StockTradingEnv
from rl.model.models import DRLAgent
from rl.preprocessing.data import data_split
from rl.preprocessing.preprocessors import FeatureEngineer


ARCHIVE = "848a6114a10cc603167e780646dc793eaffd3bbe"
SEEDS = range(5)
TIMESTEPS = 100_000
REPORTED = {"annual_return": 0.5551, "sharpe": 1.38}
PACKAGES = (
    "empyrical", "gym", "int-date", "numpy", "pandas", "stable-baselines3",
    "stockstats", "tensorboard", "torch", "yfinance",
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    temporary = path.with_suffix(".partial")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def prepare(prices, output, source):
    if (output / "manifest.json").exists():
        raise ValueError("Use a new output directory to prepare a different input")
    raw = pd.read_csv(prices, float_precision="round_trip")
    tickers = sorted(config.SP500_20_TICKER)
    raw = raw.sort_values(["date", "tic"], ignore_index=True)
    if raw.duplicated(["date", "tic"]).any():
        raise ValueError("Duplicate ticker-session observations")
    if sorted(raw.tic.unique()) != tickers:
        raise ValueError("Price panel does not match the archived ticker list")
    if not np.isfinite(raw[["open", "high", "low", "close", "volume"]]).all().all():
        raise ValueError("Price panel contains nonfinite values")
    # The complete grid in notebook cell 17 is equivalent to this inner-date
    # grid: cell 17 removes all dates absent from the preprocessed panel.
    processed = FeatureEngineer(
        use_technical_indicator=True,
        tech_indicator_list=config.TECHNICAL_INDICATORS_LIST,
        use_turbulence=True,
        user_defined_feature=False,
    ).preprocess_data(raw)
    index = pd.MultiIndex.from_product(
        [sorted(processed.date.unique()), tickers], names=["date", "tic"]
    )
    full = processed.set_index(["date", "tic"]).reindex(index).fillna(0).reset_index()
    train = data_split(full, config.START_DATE, config.SPLIT_DATE)
    test = data_split(full, config.SPLIT_DATE, config.END_DATE)
    train_sessions, test_sessions = train.date.nunique(), test.date.nunique()
    if (train_sessions, test_sessions) != (4779, 505):
        raise ValueError(f"Unexpected train/test session counts: {train_sessions}/{test_sessions}")
    if list(test.date.iloc[[0, -1]]) != ["2019-01-02", "2020-12-31"]:
        raise ValueError("Unexpected evaluation endpoints")
    features = ["close", *config.TECHNICAL_INDICATORS_LIST]
    if not np.isfinite(full[features]).all().all():
        raise ValueError("Nonfinite environment observations")

    output.mkdir(parents=True, exist_ok=True)
    full.to_pickle(output / "features.pkl")
    write_json(output / "manifest.json", {
        "archive_commit": ARCHIVE,
        "archive_env_sha256": digest(Path(sys.modules[StockTradingEnv.__module__].__file__)),
        "runner_sha256": digest(Path(__file__)),
        "protocol_sha256": digest(Path(__file__).with_name("protocol.md")),
        "input_source": source,
        "input_sha256": digest(prices),
        "feature_sha256": digest(output / "features.pkl"),
        "raw_rows": len(raw),
        "feature_rows": len(full),
        "train_sessions": train_sessions,
        "test_sessions": test_sessions,
        "tickers": tickers,
        "python": platform.python_version(),
        "platform": platform.platform(),
        "packages": {package: version(package) for package in PACKAGES},
        "seeds": list(SEEDS),
        "requested_timesteps": TIMESTEPS,
    })


def train_seed(output, seed):
    seed_dir = output / f"seed-{seed}"
    seed_dir.mkdir(exist_ok=True)
    if (seed_dir / "metrics.json").exists():
        raise ValueError(f"Seed {seed} already has results")
    manifest = json.loads((output / "manifest.json").read_text())
    path = output / "features.pkl"
    if digest(path) != manifest["feature_sha256"]:
        raise ValueError("Feature panel differs from the manifest")
    if digest(Path(__file__)) != manifest["runner_sha256"]:
        raise ValueError("Runner differs from the manifest")
    full = pd.read_pickle(path)
    train = data_split(full, config.START_DATE, config.SPLIT_DATE)
    test = data_split(full, config.SPLIT_DATE, config.END_DATE)
    tickers = len(config.SP500_20_TICKER)
    indicators = config.TECHNICAL_INDICATORS_LIST
    params = {
        "hmax": 100,
        "initial_amount": 1_000_000,
        "buy_cost_pct": 0.001,
        "sell_cost_pct": 0.001,
        "state_space": 1 + (2 + len(indicators)) * tickers,
        "stock_dim": tickers,
        "tech_indicator_list": indicators,
        "action_space": tickers,
        "reward_scaling": 1e-6,
    }
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    config.TENSORBOARD_LOG_DIR = str(seed_dir / "tensorboard")
    env, _ = StockTradingEnv(train, **params).get_sb_env()
    agent = DRLAgent(env)
    model = agent.get_model("ddpg", model_kwargs={
        "batch_size": 128,
        "buffer_size": 10_000,
        "learning_rate": 0.0005,
        "seed": seed,
        "device": "cpu",
    })
    agent.train_model(model, tb_log_name="ddpg", total_timesteps=TIMESTEPS)
    equity, _ = DRLAgent.DRL_prediction(model, StockTradingEnv(test, **params))
    if list(equity.date) != list(test.date.unique()):
        raise ValueError("Prediction did not return the complete evaluation path")
    if not np.isfinite(equity.account_value).all():
        raise ValueError("Nonfinite equity")
    returns = equity.account_value.pct_change()
    sharpe = empyrical.sharpe_ratio(returns)
    equity.to_csv(seed_dir / "equity.csv", index=False)
    write_json(seed_dir / "metrics.json", {
        "seed": seed,
        "actual_timesteps": model.num_timesteps,
        "annual_return": float(empyrical.annual_return(returns)),
        "sharpe": float(sharpe) if np.isfinite(sharpe) else None,
        "max_drawdown": float(empyrical.max_drawdown(returns)),
    })


def summarize(output):
    runs = []
    for seed in SEEDS:
        run = json.loads((output / f"seed-{seed}" / "metrics.json").read_text())
        if run["seed"] != seed or run["actual_timesteps"] < TIMESTEPS:
            raise ValueError(f"Incomplete result for seed {seed}")
        runs.append(run)
    metrics = {}
    for metric in ("annual_return", "sharpe", "max_drawdown"):
        values = [run[metric] for run in runs if run[metric] is not None]
        metrics[metric] = statistics_for(values)
        if metric in REPORTED:
            metrics[metric]["reported"] = REPORTED[metric]
            metrics[metric]["seeds_at_or_above_reported"] = sum(
                value >= REPORTED[metric] for value in values
            )
    write_json(output / "summary.json", {"runs": runs, "metrics": metrics})


def statistics_for(values):
    return {
        "defined_seeds": len(values),
        "mean": statistics.mean(values) if values else None,
        "sample_sd": statistics.stdev(values) if len(values) > 1 else None,
        "min": min(values, default=None),
        "max": max(values, default=None),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    modes = parser.add_subparsers(dest="mode", required=True)
    prep = modes.add_parser("prepare")
    prep.add_argument("prices", type=Path)
    prep.add_argument("--source", required=True, choices=("2021 Yahoo snapshot", "refreshed Yahoo"))
    train = modes.add_parser("train")
    train.add_argument("seed", type=int, choices=SEEDS)
    modes.add_parser("summarize")
    args = parser.parse_args()
    if version("stable-baselines3") != "0.11.0a4":
        parser.error("Stable-Baselines3 0.11.0a4 is required")
    if args.mode == "prepare":
        prepare(args.prices, args.output, args.source)
    elif args.mode == "train":
        train_seed(args.output, args.seed)
    else:
        summarize(args.output)


if __name__ == "__main__":
    main()
