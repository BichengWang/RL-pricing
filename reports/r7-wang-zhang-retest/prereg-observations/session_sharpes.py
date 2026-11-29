"""Read-only: list the once-trained test-window tear-sheet lines stored in the 2021 notebooks.

Purpose: check whether a history-based variance of trial Sharpe ratios (for the DSR)
can be built from stored outputs. Reads git objects only; writes nothing in the repository.
Run: python session_sharpes.py <repository root>
"""
import json
import re
import subprocess
import sys

REPO = sys.argv[1]
SESSIONS = ["c31b3c8", "7d56c53", "6ce8688", "ea8ef30", "3b608ce", "848a611"]
PAT = re.compile(r"(evaluation_\w+ performance backtest|Annual return\s+[-\d.]+|Sharpe ratio\s+[-\d.]+)")

for sha in SESSIONS:
    raw = subprocess.run(["git", "-C", REPO, "show", f"{sha}:rl_portfolio_trading.ipynb"],
                         capture_output=True, check=True).stdout
    nb = json.loads(raw)
    print(f"== {sha}")
    for i, cell in enumerate(nb["cells"]):
        for out in cell.get("outputs", []):
            text = out.get("text") or out.get("data", {}).get("text/plain", "") or ""
            text = "".join(text)
            if "Evaluation Period" not in text and "evaluation_" not in text:
                continue
            seg = text.split("Evaluation Period")[-1] if "Evaluation Period" in text else text
            hits = [m.group(0) for m in PAT.finditer(seg)]
            if hits:
                print(f"  cell {i}: " + " | ".join(hits))
