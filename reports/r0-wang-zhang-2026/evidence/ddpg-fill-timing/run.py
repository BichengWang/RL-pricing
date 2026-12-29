"""Paired DDPG runs that differ only in the fill: signal close or next open. See protocol.md.

Run with the archived `rl` package on PYTHONPATH and the December runtime (../ddpg-2021-reconstruction/runtime.txt):

    python run.py WORK download
    python run.py WORK prepare
    python run.py WORK train {close,open} SEED
    python run.py WORK summarize RESULTS.json
"""

import argparse
import hashlib
import json
import shutil
import statistics
import sys
from pathlib import Path

import pandas as pd

DECEMBER = Path(__file__).resolve().parent.parent / "ddpg-2021-reconstruction"
sys.path.insert(0, str(DECEMBER))
import replicate  # noqa: E402
from rl.config.config import END_DATE, SP500_20_TICKER, START_DATE  # noqa: E402

ARMS = ("close", "open")
METRICS = ("annual_return", "sharpe", "max_drawdown")


class NextOpenEnv(replicate.StockTradingEnv):
    """The archived environment, with each order filled at the next session's adjusted open."""

    fills = None  # Series of adjusted opens indexed by (date, tic)

    def __init__(self, df, **params):
        self._opens = self.fills.reindex(pd.MultiIndex.from_frame(df[["date", "tic"]])).to_numpy()
        if not (self._opens > 0).all():
            raise ValueError("Missing fill price")
        self._opens = self._opens.reshape(-1, params["stock_dim"])
        super().__init__(df, **params)

    def _at_next_open(self, trade, index, action):
        close = self.state[index + 1]
        self.state[index + 1] = self._opens[self.day + 1, index]
        try:
            return trade(index, action)
        finally:
            self.state[index + 1] = close

    def _sell_stock(self, index, action):
        return self._at_next_open(super()._sell_stock, index, action)

    def _buy_stock(self, index, action):
        return self._at_next_open(super()._buy_stock, index, action)


def download(work):
    import yfinance as yf

    prices, fills = [], []
    for ticker in SP500_20_TICKER:
        raw = yf.Ticker(ticker).history(start=START_DATE, end=END_DATE, auto_adjust=False, actions=False, raise_errors=True).dropna()
        dates = raw.index.strftime("%Y-%m-%d")
        frame = raw[["Open", "High", "Low", "Adj Close", "Volume"]].copy()
        frame.columns = ["open", "high", "low", "close", "volume"]
        frame["tic"], frame["date"], frame["day"] = ticker, dates, raw.index.dayofweek
        prices.append(frame)
        fills.append(pd.DataFrame({"date": dates, "tic": ticker, "fill": (raw["Open"] * raw["Adj Close"] / raw["Close"]).to_numpy()}))
    work.mkdir(parents=True)
    for name, frames in (("prices.csv", prices), ("fills.csv", fills)):
        pd.concat(frames, ignore_index=True).sort_values(["date", "tic"]).to_csv(work / name, index=False)


def prepare(work):
    replicate.prepare(work / "prices.csv", work / "close", "refreshed Yahoo")
    shutil.copytree(work / "close", work / "open")


def train(work, arm, seed):
    if arm == "open":
        NextOpenEnv.fills = pd.read_csv(work / "fills.csv", float_precision="round_trip").set_index(["date", "tic"])["fill"]
        replicate.StockTradingEnv = NextOpenEnv
    replicate.train_seed(work / arm, seed)


def summarize(work, output):
    runs, equity = {}, {}
    for arm in ARMS:
        replicate.summarize(work / arm)
        summary = json.loads((work / arm / "summary.json").read_text())
        runs[arm] = summary
        curves = [pd.read_csv(work / arm / f"seed-{seed}" / "equity.csv") for seed in replicate.SEEDS]
        dates = list(curves[0].date)
        equity[arm] = [list(curve.account_value) for curve in curves]
    differences = {}
    for metric in METRICS:
        values = [late[metric] - early[metric] for late, early in zip(runs["open"]["runs"], runs["close"]["runs"])]
        differences[metric] = {"by_seed": values, "mean": statistics.mean(values), "sample_sd": statistics.stdev(values),
                               "min": min(values), "max": max(values), "positive": sum(value > 0 for value in values)}
    manifest = json.loads((work / "close" / "manifest.json").read_text())
    for name, path in (("fill_runner_sha256", Path(__file__)), ("fill_protocol_sha256", Path(__file__).with_name("protocol.md")), ("fills_sha256", work / "fills.csv")):
        manifest[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    result = {"manifest": manifest, "arms": runs, "open_minus_close": differences, "dates": dates, "equity": equity}
    output.write_text(json.dumps(result, allow_nan=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("work", type=Path)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("download")
    modes.add_parser("prepare")
    command = modes.add_parser("train")
    command.add_argument("arm", choices=ARMS)
    command.add_argument("seed", type=int, choices=replicate.SEEDS)
    modes.add_parser("summarize").add_argument("output", type=Path)
    args = parser.parse_args()
    if args.mode == "download":
        download(args.work)
    elif args.mode == "prepare":
        prepare(args.work)
    elif args.mode == "train":
        train(args.work, args.arm, args.seed)
    else:
        summarize(args.work, args.output)


if __name__ == "__main__":
    main()
