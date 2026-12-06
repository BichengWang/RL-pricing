"""Reconstruct the archived YahooDownloader table using a current client."""

import argparse
from pathlib import Path

import pandas as pd
import yfinance as yf

from rl.config.config import END_DATE, SP500_20_TICKER, START_DATE


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output already exists")

    frames = []
    for ticker in SP500_20_TICKER:
        prices = yf.Ticker(ticker).history(
            start=START_DATE, end=END_DATE, auto_adjust=False, actions=False,
            raise_errors=True,
        )
        if prices.empty:
            raise ValueError(f"No data for {ticker}")
        frame = prices[["Open", "High", "Low", "Adj Close", "Volume"]].copy()
        frame.columns = ["open", "high", "low", "close", "volume"]
        frame["tic"] = ticker
        frame["date"] = frame.index.strftime("%Y-%m-%d")
        frame["day"] = frame.index.dayofweek
        frames.append(frame.dropna())
        print(f"{ticker}: {len(frames[-1])} rows", flush=True)

    panel = pd.concat(frames, ignore_index=True).sort_values(["date", "tic"])
    output = args.output.with_suffix(".partial")
    panel.to_csv(output, index=False)
    output.replace(args.output)


if __name__ == "__main__":
    main()
