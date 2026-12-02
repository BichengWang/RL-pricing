"""Run one unscored R2 calibration decision; keep the full state in a private directory."""

import argparse
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

from pydantic import BaseModel

from rl.bench.policies.tradingagents import PINNED_COMMIT, TradingAgentsPolicy, usage_cost

DECISION_DATE = "2023-12-29"
MODELS = {
    "N": ("gpt-6-luna", "gpt-6-sol"),
    "P": ("gpt-4o-mini-2024-07-18", "gpt-4o-2024-08-06"),
}


def encode_state(value):
    if isinstance(value, BaseModel):
        return value.model_dump(mode="json")
    raise TypeError(f"Cannot serialize state value of type {type(value).__name__}")


def save(path, payload):
    data = (json.dumps(payload, sort_keys=True, indent=2, default=encode_state) + "\n").encode()
    temp = path.with_suffix(".tmp")
    temp.write_bytes(data)
    temp.replace(path)
    return hashlib.sha256(data).hexdigest()


def local_endpoint():
    base = os.environ["OPENAI_BASE_URL"].rstrip("/")
    endpoint = urlsplit(base)
    if (endpoint.hostname not in {"localhost", "127.0.0.1", "::1"}
            or endpoint.scheme not in {"http", "https"} or endpoint.path != "/v1"
            or endpoint.username or endpoint.password or endpoint.query or endpoint.fragment):
        raise ValueError("R2 requires a loopback gateway with a /v1 endpoint.")
    return base


def run(arm, ticker, output):
    for name in ("OPENAI_BASE_URL", "OPENAI_API_KEY", "FRED_API_KEY", "SEC_EDGAR_USER_AGENT"):
        if not os.environ.get(name):
            raise ValueError(f"Set {name} before running the calibration.")
    base = local_endpoint()

    output.mkdir(parents=True, exist_ok=True)
    directory = output / f"{arm}-{ticker}"
    directory.mkdir(mode=0o700)  # A repeated invocation cannot overwrite a prior result.
    quick, deep = MODELS[arm]
    receipt = {
        "phase": "dry_run", "arm": arm, "ticker": ticker, "decision_date": DECISION_DATE,
        "quick": quick, "deep": deep, "tradingagents_commit": PINNED_COMMIT, "endpoint": base,
        "started_utc": datetime.now(timezone.utc).isoformat(), "status": "started",
    }
    save(directory / "receipt.json", receipt)
    policy = None
    try:
        settings = {"openai_reasoning_effort": "medium"} if arm == "N" else {}
        policy = TradingAgentsPolicy(quick_think_llm=quick, deep_think_llm=deep,
                                     config_overrides=settings, workdir=str(directory / "work"))
        graph = policy._graph
        for client in (graph.quick_thinking_llm, graph.deep_thinking_llm):
            if str(client.root_client.base_url).rstrip("/") != base:
                raise ValueError("The graph client and preflight resolved different endpoints.")
        state, signal = graph.propagate(ticker, DECISION_DATE)
        receipt["state_sha256"] = save(directory / "state.json", state)
        receipt["rating"] = str(signal)
        decision_text = str(state.get("final_trade_decision") or "")
        receipt["decision_sha256"] = hashlib.sha256(decision_text.encode()).hexdigest()
        usage = policy.usage.snapshot()
        for requested in (quick, deep):
            if not any(m == requested or m.startswith(requested + "-") for m in usage):
                raise ValueError(f"Missing reported token usage from {requested}.")
        receipt["status"] = "completed"
    except Exception as error:
        receipt["status"] = "failed"
        receipt["error_type"] = type(error).__name__
        raise
    finally:
        if policy is not None:
            usage = policy.usage.snapshot()
            receipt["usage"] = usage
            receipt["equivalent_usd"], receipt["unpriced_models"] = usage_cost(usage, policy.prices_usd_per_mtok)
        receipt["finished_utc"] = datetime.now(timezone.utc).isoformat()
        save(directory / "receipt.json", receipt)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arm", required=True, choices=MODELS)
    parser.add_argument("--ticker", required=True, choices=("AAPL", "GOOGL", "AMZN"))
    parser.add_argument("--output", required=True, type=Path, help="Private local evidence directory")
    args = parser.parse_args()
    run(args.arm, args.ticker, args.output)
