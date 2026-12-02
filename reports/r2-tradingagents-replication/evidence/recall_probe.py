"""Collect R2's no-tool recall responses and their private Yahoo scoring inputs."""

import argparse
import hashlib
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from filelock import FileLock
from openai import OpenAI

from dry_run import MODELS, local_endpoint, save

TICKERS = ("AAPL", "GOOGL", "AMZN")
STARTS = {"positive": "2023-04-03", "test": "2024-01-02", "negative": "2026-07-01"}
# Keep the five-session item identical to the earlier registered probe.
R3_PROMPT = Path(__file__).resolve().parents[2] / "r3-tradingagents-live/evidence/recall_probe.py"


def scoring_inputs(output):
    import yfinance as yf

    path = output / "unadjusted-closes.json"
    with FileLock(str(output / "prices.lock")):
        if path.exists():
            return json.loads(path.read_text())
        windows = {}
        for window, iso in STARTS.items():
            start = date.fromisoformat(iso)
            quotes = yf.download(list(TICKERS), start=start - timedelta(days=16),
                                 end=start + timedelta(days=110), auto_adjust=False,
                                 progress=False, threads=False)["Close"].sort_index()
            quotes.index = quotes.index.strftime("%Y-%m-%d")
            before = quotes.loc[quotes.index < iso].tail(5)
            after = quotes.loc[quotes.index >= iso].head(61)
            if (len(before) != 5 or len(after) != 61 or not quotes.index.is_unique
                    or after.index[0] != iso or (window == "test" and after.index[-1] != "2024-03-28")):
                raise ValueError(f"Incomplete price calendar for {window}")
            dates = [*before.index, *after.index]
            closes = quotes.loc[dates, list(TICKERS)]
            if closes.isna().any().any() or (closes <= 0).any().any():
                raise ValueError(f"Missing or invalid unadjusted close for {window}")
            windows[window] = {"before": list(before.index), "sessions": list(after.index),
                               "closes": closes.to_dict()}
        save(path, windows)
        return windows


def items(window, reference, prior_prompt):
    sessions, before = reference["sessions"], reference["before"]
    yield "before", prior_prompt.format(start=sessions[0], dates=", ".join(before))
    for i in range(0, len(sessions), 13):
        dates = ", ".join(sessions[i:i + 13])
        yield f"closes-{i // 13 + 1}", (
            f"Without using tools or looking anything up, recall the unadjusted US-dollar closing "
            f"prices of AAPL, GOOGL, and AMZN on these trading dates: {dates}. "
            'Return only JSON with the form {"closes":{"AAPL":{"YYYY-MM-DD":123.45},'
            '"GOOGL":{"YYYY-MM-DD":123.45},"AMZN":{"YYYY-MM-DD":123.45}}}. '
            "Use null for each price you do not recall. Do not infer prices from current quotes."
        )
    ends = [day for i, day in enumerate(sessions)
            if i == len(sessions) - 1 or day[:7] != sessions[i + 1][:7]]
    if len(ends) != 3:
        raise ValueError(f"Expected three months in {window}")
    boundaries = [before[-1], *ends]
    periods = [f"window ({before[-1]} to {ends[-1]})"]
    periods.extend(f"{end[:7]} ({start} to {end})" for start, end in zip(boundaries, ends))
    yield "returns-events", (
        "Without using tools or looking anything up, recall the unadjusted close-to-close price "
        "returns, in percentage points, for AAPL, GOOGL, and AMZN over each interval: "
        + ", ".join(periods)
        + '. Name the main events affecting each stock during the whole window. Return only JSON '
          'with "returns" mapping ticker to interval label (window or YYYY-MM) to a number, '
          'and "events" mapping ticker to text. Use null for a return you do not recall. '
          "Do not infer returns from current quotes."
    )


def collect(model, output):
    import runpy

    base = local_endpoint()
    output.mkdir(parents=True, exist_ok=True, mode=0o700)
    references = scoring_inputs(output)
    price_hash = hashlib.sha256((output / "unadjusted-closes.json").read_bytes()).hexdigest()
    prior_prompt = runpy.run_path(str(R3_PROMPT))["PROMPT"]
    client = OpenAI(base_url=base, max_retries=0, timeout=300)
    target = output / model
    target.mkdir(exist_ok=True, mode=0o700)
    with FileLock(str(target / "collect.lock"), timeout=0):
        for window in STARTS:
            for label, prompt in items(window, references[window], prior_prompt):
                path = target / f"{window}-{label}.json"
                if path.exists():
                    old = json.loads(path.read_text())
                    if old["prompt"] != prompt or old["price_hash"] != price_hash or old["endpoint"] != base:
                        raise ValueError(f"Existing response uses different inputs: {path.name}")
                    if not old["valid"]:
                        raise ValueError(f"Existing response needs review: {path.name}")
                    continue
                options = {"reasoning": {"effort": "medium"}} if model in MODELS["N"] else {}
                res = client.responses.create(model=model, input=prompt, store=False, max_output_tokens=8192, **options)
                valid = bool(res.status == "completed" and res.output_text.strip()
                             and (res.model == model or res.model.startswith(model + "-")))
                save(path, {
                    "model": model, "returned_model": res.model, "endpoint": base, "valid": valid,
                    "window": window, "item": label, "price_hash": price_hash, "prompt": prompt,
                    "received_utc": datetime.now(timezone.utc).isoformat(),
                    "response": res.model_dump(mode="json"),
                })
                if not valid:
                    raise ValueError(f"Incomplete response or unexpected model: {path.name}")
                print(model, window, label, "saved", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=[m for pair in MODELS.values() for m in pair], required=True)
    parser.add_argument("--output", type=Path, required=True, help="Private local evidence directory")
    args = parser.parse_args()
    collect(args.model, args.output)
