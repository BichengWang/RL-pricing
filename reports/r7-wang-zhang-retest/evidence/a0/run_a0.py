"""R7 A0: re-read committed records without fitting, trading or downloading."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd

from rl.bench import scoring

from git_records import RecordError, build_records
from market_a0 import time_analysis

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
R0 = Path("reports/r0-wang-zhang-2026")
BOARD = Path("leaderboard/historical/paper-2021")
SHARE = R0 / "evidence/paper-2021-share-env.json"
EQUITY = R0 / "evidence/paper-2021-share-env-equity.json"
R0_SUMMARY = R0 / "evidence/summary.json"
REGISTRATION = "b243018fb1cfd5553aec26f4c129187a0fa3b089"
ADDENDUM = "a8df588d14b2c7361ec5c59b2db7150c26c6dfa0"
AGENTS = ("a2c", "ppo", "ddpg", "td3", "sac")
CURVE_TOLERANCE = 1e-4


class GateError(ValueError):
    """The registration does not allow analysis to continue."""


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n",
                    encoding="utf-8")


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.PIPE)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def check_inputs(root):
    """Validate all pinned files and history without running any statistic."""
    pins = read_json(HERE / "inputs.json")
    files = {}
    for row in pins["committed_files"]:
        path = row["path"]
        if not (root / path).is_file():
            raise GateError(f"X1: missing registered file {path}")
        digest = sha256((root / path).read_bytes())
        if digest != row["sha256"]:
            raise GateError(f"X1: {path} has SHA-256 {digest}, expected {row['sha256']}")
        files[path] = digest
    blobs = {}
    for row in pins["git_objects"]:
        ref = f"{row['commit']}:{row['path']}"
        blob = git(root, "rev-parse", "--verify", ref).decode().strip()
        if blob != row["blob"]:
            raise GateError(f"X1: {ref} resolved to {blob}, expected {row['blob']}")
        blobs[blob] = sha256(git(root, "cat-file", "blob", blob))
    for blob in pins["scan_rule"]["expected_distinct_blobs"]:
        if blob not in blobs:
            blobs[blob] = sha256(git(root, "cat-file", "blob", blob))
    git(root, "merge-base", "--is-ancestor", REGISTRATION, "HEAD")
    git(root, "merge-base", "--is-ancestor", ADDENDUM, "HEAD")
    return {"files": files, "blobs": blobs, "v1_source": pins["v1_source"]}


def _r0_critical(summary):
    """Select the R0 fields used by A0; unrelated report changes do not void it."""
    def used(row):
        return ({key: row[key]["values"] for key in ("sharpe", "annual_return", "max_drawdown")}
                | {key: row[key] for key in ("delta_sharpe", "p_value", "avg_sharpe", "alpha", "beta")})

    return {"per_setup": {setup: {agent: used(row) for agent, row in agents.items()}
                          for setup, agents in summary["per_setup"].items()},
            "lstm": used(summary["lstm"]), "share_env_one_over_n": summary["share_env_one_over_n"]}


def _differences(expected, actual, path=""):
    if isinstance(expected, dict) and isinstance(actual, dict):
        for key in sorted(expected.keys() | actual.keys()):
            label = f"{path}.{key}" if path else key
            if key in expected and key in actual:
                yield from _differences(expected[key], actual[key], label)
            else:
                yield label
    elif isinstance(expected, list) and isinstance(actual, list) and len(expected) == len(actual):
        for i, (a, b) in enumerate(zip(expected, actual)):
            yield from _differences(a, b, f"{path}[{i}]")
    elif type(expected) in (int, float) and type(actual) in (int, float):
        if not math.isclose(expected, actual, rel_tol=0, abs_tol=1e-9):
            yield path
    elif expected != actual:
        yield path


def reproduce_r0(root, log):
    """Run the original analyzer in isolation: never overwrite the checked-in report."""
    with TemporaryDirectory(prefix="r7-r0-") as tmp:
        scratch = Path(tmp)
        dest = scratch / R0
        dest.mkdir(parents=True)
        shutil.copytree(root / R0 / "evidence", dest / "evidence")
        (scratch / "leaderboard").symlink_to(root / "leaderboard", target_is_directory=True)
        env = os.environ | {"PYTHONPATH": str(root)}
        result = subprocess.run([sys.executable, str(dest / "evidence/analyze.py")], cwd=root,
                                env=env, capture_output=True, text=True)
        if result.returncode:
            log.write(result.stdout + result.stderr)
            raise GateError(f"X2: original R0 analyzer failed (exit {result.returncode})")
        expected, actual = read_json(root / R0_SUMMARY), read_json(scratch / R0_SUMMARY)
        critical = list(_differences(_r0_critical(expected), _r0_critical(actual)))
        if critical:
            raise GateError("X2: R0 fields changed: " + ", ".join(critical))
        other = list(_differences(expected, actual))
        for path in (R0 / "claims.json", R0 / "evidence/tables.md"):
            if (root / path).read_bytes() != (scratch / path).read_bytes():
                other.append(path.as_posix())
        log.write("R0 critical fields identical. Other R0 changes: " + (", ".join(other) or "none") + "\n")
        return expected, other


def _daily(equity, count):
    e = np.asarray(equity, dtype=float)
    if e.shape != (count,) or not np.all(np.isfinite(e) & (e > 0)):
        raise GateError(f"X2: expected {count} positive, finite daily account values")
    return e[1:] / e[:-1] - 1


def _seed_matrix(runs):
    if sorted(runs) != list(range(5)):
        raise GateError(f"X2: expected seeds 0–4, got {sorted(runs)}")
    return np.stack([runs[seed] for seed in range(5)])


def load_curves(root):
    """A/B have 504 returns; C has 505. Comparing mismatched dates is invalid."""
    eq = read_json(root / EQUITY)
    share = read_json(root / SHARE)
    reported = {(row["turbulence_rule"], row["agent"], row["seed"]): row for row in share["runs"]}
    groups = {setup: {agent: {} for agent in AGENTS} for setup in ("A", "B")}
    worst = 0.0
    for row in eq["runs"]:
        flag, agent, seed = row["turbulence_rule"], row["agent"], row["seed"]
        actual = _daily(row["equity"], 505)
        expected = reported.pop((flag, agent, seed))
        metrics = scoring.metrics(actual, 252)
        for left, right in (("sharpe", "sharpe"), ("cagr", "annual_return"), ("max_drawdown", "max_drawdown")):
            diff = abs(metrics[left] - expected[right])
            if not math.isfinite(diff) or diff > CURVE_TOLERANCE:
                raise GateError(f"X2: curve differs from [S] for {agent}, seed {seed}, rule={flag}, {right}: {diff}")
            worst = max(worst, diff)
        groups["A" if flag else "B"][agent][seed] = actual
    if reported:
        raise GateError(f"X2: missing curves for {sorted(reported)}")
    dates = {"A": eq["dates"], "B": eq["dates"]}
    if len(eq["dates"]) != 505 or eq["dates"][::504] != ["2019-01-02", "2020-12-31"]:
        raise GateError("X2: unexpected A/B dates")
    benchmark_ab = _daily(eq["equal_weight_buy_and_hold"], 505)
    curves = {setup: {agent: _seed_matrix(runs) for agent, runs in agents.items()} | {"1/N": benchmark_ab}
              for setup, agents in groups.items()}
    benchmark = read_json(root / BOARD / "equal-weight-buy-hold.json")
    dates["C"] = benchmark["dates"]
    if len(dates["C"]) != 506 or dates["C"][1:] != dates["B"] or dates["C"][0] != "2018-12-31":
        raise GateError("X2: unexpected C dates")
    curves["C"] = {"1/N": _daily(benchmark["runs"][0]["equity"], 506)}
    for agent in (*AGENTS, "lstm"):
        record = read_json(root / BOARD / f"{'lstm-forecast' if agent == 'lstm' else agent}.json")
        if record["dates"] != dates["C"] or record["periods_per_year"] != 252:
            raise GateError(f"X2: C {agent} has inconsistent dates or frequency")
        curves["C"][agent] = _seed_matrix({run["seed"]: _daily(run["equity"], 506) for run in record["runs"]})
    return curves, dates, worst


def run(root, out, *, boot=20_000, seeds=(0, 1)):
    from figures_a0 import render_figures
    from report_a0 import collate, v1_tables, write_tables

    start = datetime.now(timezone.utc)
    manifest = check_inputs(root)
    out.mkdir(parents=True, exist_ok=True)
    with (out / "run.log").open("w", encoding="utf-8") as log:
        r0, noncritical = reproduce_r0(root, log)
        curves, dates, worst = load_curves(root)
        log.write(f"Maximum absolute error vs [S]: {worst:.9g}\n")
        history = build_records(root)
        write_json(out / "history.json", history)
        printed = v1_tables(read_json(HERE / "v1_cells.json"))
        market = time_analysis(curves, boot=boot, seeds=seeds, primary_path=out / "primary.json",
                               v1_sharpe={agent: printed[agent]["sharpe"] for agent in AGENTS})
        summary, readings = collate(r0, history, printed, curves, market)
        summary["r0_gate"] = {"max_abs_curve_error": worst, "noncritical_changes": noncritical}
        write_json(out / "summary.json", summary)
        write_json(out / "readings.json", readings)
        write_tables(summary, out / "tables.md")
        render_figures(summary, history, printed, curves, dates, out / "figures")
        manifest.update(registration=REGISTRATION, addendum=ADDENDUM,
                        code=git(root, "rev-parse", "HEAD").decode().strip(),
                        python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__,
                        platform=platform.platform(), boot=boot, seeds=list(seeds),
                        blocks={"automatic": "Politis–White with Patton correction",
                                "grid": [1, 4, 8, 16, 32, 63], "stationary_reference": 8})
        write_json(out / "manifest.json", manifest)
        log.write("A0 completed without any training, backtest or data download.\n")
    write_json(out / "run_times.json", {"start_utc": start.isoformat(),
                                      "end_utc": datetime.now(timezone.utc).isoformat()})
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-inputs", action="store_true")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--boot", type=int, choices=(20_000,), default=20_000)
    parser.add_argument("--seeds", type=int, nargs=2, default=(0, 1))
    args = parser.parse_args(argv)
    if args.check_inputs == (args.out is not None):
        parser.error("choose exactly one of --check-inputs or --out")
    if list(args.seeds) != [0, 1]:
        parser.error("the registration fixes --seeds 0 1")
    try:
        if args.check_inputs:
            result = check_inputs(ROOT)
            print(f"Matched {len(result['files'])} files and {len(result['blobs'])} git blobs.")
        else:
            run(ROOT, args.out.resolve(), boot=args.boot, seeds=args.seeds)
    except (GateError, RecordError, subprocess.CalledProcessError, OSError, KeyError) as error:
        print(f"A0 stopped: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
