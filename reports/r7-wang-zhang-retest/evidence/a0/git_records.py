#!/usr/bin/env python3
"""R7 A0 record extraction from the committed 2021 git objects.

Registration: reports/r7-wang-zhang-retest/preregistration.md, sections 5.1,
5.2, 5.3, 7.6, 10.2 and decisions D10/D11.  This module reads only committed
files and git objects: it trains nothing, runs no backtest, downloads
nothing, and writes no per-ticker price.  v1's source is checked once by
check_v1_cells.py (D10) and is never read here.

Public API (stable for run_a0.py):

    SCHEMA = "r7-a0-history/1"
    build_records(repo_root) -> dict
    write_history(records, path) -> None
    main(argv) -> int                      # CLI: --repo, --out

`build_records` returns a JSON-compatible dict with these top-level keys:

    schema
    blobs            every section-5.2 object: commit, path, blob,
                     sha256_bytes, size, used_for
    tables           table4/table3 full traces, cell ids, row/metric
                     indices, conversion units, match counts and mismatches
    ddpg_retrained_scan
                     the section-5.2 scan rule: paths, expected blobs,
                     every distinct blob found and each matching block
    history          sessions S1-S6 and RS1-RS9, the 80-step SAC trial,
                     the one-pass DDPG, printed get_model kwargs and the
                     README line
    trial_counts     per-agent valid once-trained counts, N=21/46 and the
                     rolling repeats
    references       SPY, 1/N, the 100-share basket, cash, the one-pass
                     DDPG and the D11 cap values
    state_vectors    provenance only (blob, cell, output index, sha256 of
                     the printed string); never the prices
    checks           computed known items, per-cell K14 counts and the
                     section-7.6/K14 conflict
    facts            C-60, C-61, C-70 and C-85 inputs/flags, the TD3
                     precision mismatch, and the D11 cap set

The trace's `stored` copy is the one with the most decimals, as section 7.6
requires.  `match` is that copy's rounding.  `k14_match` additionally accepts
any other stored copy that rounds to the printed value; this is the only way
to reproduce K14's 71/72 (TD3's six-decimal drawdown is -25.2347%, which
rounds to -25.23%, while the three-decimal tear sheet stores -25.235% and
rounds to v1's -25.24%).  Both counts are reported; nothing is hidden.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import math
import re
import subprocess
from decimal import Decimal, ROUND_HALF_UP
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = "r7-a0-history/1"
AGENTS = ("a2c", "ppo", "ddpg", "td3", "sac")
N_GRID = [1, 2, 3, 4, 5, 7, 10, 15, 21, 30, 46, 50, 100]
N_MARKERS = [4, 21, 46]
T4_FIELDS = {
    "annual_return": ("Annual return", "percent"),
    "cumulative_return": ("Cumulative returns", "percent"),
    "sharpe": ("Sharpe ratio", "ratio"),
    "max_drawdown": ("Max drawdown", "percent"),
    "alpha": ("Alpha", "ratio"),
    "beta": ("Beta", "ratio"),
}
TABLE3_FIELDS = {
    "loss": ("loss", 1),
    "mae": ("mean_absolute_error", 1),
    "mape": ("mean_absolute_percentage_error", 1),
    "mse": ("mean_squared_error", 10**6),
    "mae_val": ("val_mean_absolute_error", 1),
    "mape_val": ("val_mean_absolute_percentage_error", 1),
    "mse_val": ("val_mean_squared_error", 10**6),
}
TABLE3_MODELS = {
    "Baseline": "lstm_0",
    "Dropout": "lstm_1",
    "MSE": "lstm_2",
    "Huber": "lstm_3",
    "Log-cosh": "lstm_4",
    "MAPE": "lstm_5",
    "Single ticker": "lstm_6",
    "Fewer units": "lstm_7",
    "More units": "lstm_9",
}


class RecordError(RuntimeError):
    """A committed input or a registered record is missing or inconsistent."""


# ---------------------------------------------------------------------------
# Git and JSON helpers


def _git(repo: Path, *args: str) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode != 0:
        raise RecordError(
            f"git {' '.join(args)} failed: {proc.stderr.decode(errors='replace').strip()}")
    return proc.stdout


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_inputs() -> dict:
    return _load_json(HERE / "inputs.json")


def load_v1_cells() -> dict:
    return _load_json(HERE / "v1_cells.json")


# ---------------------------------------------------------------------------
# Notebook and output parsing


class _TableParser(HTMLParser):
    """Collect every <table> as rows of (tag, text) cell pairs."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tables: list[list[list[tuple[str, str]]]] = []
        self._table: list[list[tuple[str, str]]] | None = None
        self._row: list[tuple[str, str]] | None = None
        self._tag: str | None = None
        self._buf: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag == "table":
            self._table = []
        elif tag == "tr" and self._table is not None:
            self._row = []
        elif tag in ("th", "td") and self._row is not None:
            self._tag = tag
            self._buf = []

    def handle_data(self, data: str) -> None:
        if self._tag is not None:
            self._buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag in ("th", "td") and self._tag is not None:
            text = re.sub(r"\s+", " ", "".join(self._buf)).strip()
            assert self._row is not None
            self._row.append((tag, text))
            self._tag = None
            self._buf = []
        elif tag == "tr" and self._row is not None and self._table is not None:
            if self._row:
                self._table.append(self._row)
            self._row = None
        elif tag == "table" and self._table is not None:
            self.tables.append(self._table)
            self._table = None


def _html_tables(text: str) -> list[list[list[tuple[str, str]]]]:
    if "<table" not in text:
        return []
    parser = _TableParser()
    parser.feed(text)
    return parser.tables


def _perf_from_table(table: list[list[tuple[str, str]]]) -> dict[str, str]:
    """Turn a pyfolio performance table into {row label: printed value}."""
    values: dict[str, str] = {}
    for row in table:
        cells = [text for _, text in row]
        if len(cells) >= 2 and cells[0] and cells[1]:
            values.setdefault(cells[0], cells[1])
    return values


def _perf_tables(text: str) -> list[dict[str, str]]:
    found = []
    for table in _html_tables(text):
        values = _perf_from_table(table)
        if "Annual return" in values:
            found.append(values)
    return found


_BLOCK_RE = re.compile(
    r"(?:^|\n)(?:evaluation_|training_|test_|train_)?([A-Za-z0-9_]+) performance backtest:"
    r"\s*\n\s*\n(.*?)dtype: float64",
    re.DOTALL,
)
_STAT_RE = re.compile(
    r"^\s*(Annual return|Cumulative returns|Sharpe ratio|Max drawdown|"
    r"Annual volatility|Calmar ratio|Stability|Omega ratio|Sortino ratio|"
    r"Skew|Kurtosis|Tail ratio|Daily value at risk)\s+(\S+)\s*$",
    re.MULTILINE,
)


def _perf_from_streams(text: str, section: str | None = None) -> dict[str, dict[str, str]]:
    if section:
        marker = f"{section} Period Perf"
        if marker in text:
            text = text.split(marker)[-1]
    found: dict[str, dict[str, str]] = {}
    for match in _BLOCK_RE.finditer(text):
        name, body = match.group(1), match.group(2)
        values = {m.group(1): m.group(2) for m in _STAT_RE.finditer(body)}
        if name != "baseline":
            found[name] = values
    return found


def _stream_text(cell: dict) -> str:
    parts = []
    for out in cell.get("outputs", []) or []:
        if "text" in out:
            parts.append("".join(out["text"]))
    return "\n".join(parts)


def _html_text(cell: dict) -> str:
    parts = []
    for out in cell.get("outputs", []) or []:
        data = out.get("data", {})
        if "text/html" in data:
            parts.append("".join(data["text/html"]))
    return "\n".join(parts)


def _cell_text(cell: dict) -> str:
    parts = []
    for out in cell.get("outputs", []) or []:
        if "text" in out:
            parts.append("".join(out["text"]))
        for kind in ("text/plain", "text/html"):
            if kind in out.get("data", {}):
                parts.append("".join(out["data"][kind]))
    return "\n".join(parts)


def _agent_from_source(cell: dict) -> str | None:
    source = "".join(cell.get("source", []))
    match = re.search(r"df_value\['([^']+)'\]", source)
    if not match:
        return None
    name = match.group(1)
    for prefix in ("evaluation_", "test_", "train_", "training_"):
        if name.startswith(prefix):
            return name[len(prefix):]
    return name


# ---------------------------------------------------------------------------
# Reader: cached git objects


class Reader:
    def __init__(self, repo_root: str | Path, inputs: dict):
        self.repo = Path(repo_root)
        self.inputs = inputs
        self._blob_ids: dict[tuple[str, str], str] = {}
        self._blobs: dict[str, bytes] = {}
        self._notebooks: dict[tuple[str, str], dict] = {}
        if not (self.repo / ".git").exists():
            # Worktrees have a .git file; git itself is the authority.
            _git(self.repo, "rev-parse", "--git-dir")

    def blob_id(self, commit: str, path: str) -> str:
        key = (commit, path)
        if key not in self._blob_ids:
            self._blob_ids[key] = _git(
                self.repo, "rev-parse", f"{commit}:{path}").decode().strip()
        return self._blob_ids[key]

    def blob(self, blob_id: str) -> bytes:
        if blob_id not in self._blobs:
            self._blobs[blob_id] = _git(self.repo, "cat-file", "blob", blob_id)
        return self._blobs[blob_id]

    def notebook(self, commit: str, path: str) -> dict:
        key = (commit, path)
        if key not in self._notebooks:
            blob_id = self.blob_id(commit, path)
            try:
                self._notebooks[key] = json.loads(self.blob(blob_id))
            except json.JSONDecodeError as exc:
                raise RecordError(f"{commit}:{path} is not notebook JSON: {exc}") from exc
        return self._notebooks[key]

    def cells(self, commit: str, path: str) -> list[dict]:
        return self.notebook(commit, path)["cells"]

    def cell(self, commit: str, path: str, index: int) -> dict:
        cells = self.cells(commit, path)
        if not 0 <= index < len(cells):
            raise RecordError(f"{commit}:{path} has no cell {index}")
        return cells[index]


# ---------------------------------------------------------------------------
# Rounding


def _raw_decimals(raw: str) -> int:
    token = raw.strip().rstrip("%").strip()
    return len(token.split(".")[1]) if "." in token else 0


def _normalise(raw: str, unit: str) -> tuple[Decimal, int]:
    """Return the value in the printed unit and its decimal places."""
    token = raw.strip()
    percent_sign = token.endswith("%")
    token = token.rstrip("%").strip()
    value = Decimal(token)
    decimals = _raw_decimals(raw)
    if unit == "percent":
        if not percent_sign:
            value = value * Decimal(100)
            decimals = max(0, decimals - 2)
    return value, decimals


def _rounded(value: Decimal, decimals: int) -> Decimal:
    quantum = Decimal(1).scaleb(-decimals)
    return value.quantize(quantum, rounding=ROUND_HALF_UP)


def _decimal_text(value: Decimal) -> str:
    text = format(value, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text or "0"


def _printed_value(printed: str) -> float:
    return float(printed.replace("\\%", "").strip())


# ---------------------------------------------------------------------------
# Section 5.2 object manifest


def _blob_manifest(reader: Reader) -> dict:
    manifest: dict[str, dict] = {}
    for entry in reader.inputs["git_objects"]:
        commit = entry["commit"]
        path = entry["path"]
        blob_id = reader.blob_id(commit, path)
        expected = entry["blob"]
        if blob_id != expected:
            raise RecordError(
                f"{commit}:{path} resolves to {blob_id}, registration says {expected}")
        data = reader.blob(blob_id)
        manifest[f"{commit}:{path}"] = {
            "commit": commit,
            "path": path,
            "blob": blob_id,
            "sha256_bytes": _sha256(data),
            "size": len(data),
            "used_for": entry.get("used_for"),
        }
        if "alternate_blobs" in entry:
            manifest[f"{commit}:{path}"]["alternate_blobs"] = entry["alternate_blobs"]
    return manifest


# ---------------------------------------------------------------------------
# Table 4 trace


def _t4_source(commit: str, path: str, cell: int, fmt: str,
               section: str | None = None, agent: str | None = None) -> dict:
    return {"commit": commit, "path": path, "cell": cell, "format": fmt,
            "section": section, "agent": agent}


T4_SPECS = [
    ("LSTM", [
        _t4_source("e2c342b", "LSTM_prediction.ipynb", 69, "html"),
    ]),
    ("LSTM (leveraged)", [
        _t4_source("e2c342b", "LSTM_prediction.ipynb", 70, "html"),
    ]),
    ("A2C", [
        _t4_source("2c4428f", "rl_portfolio_trading.ipynb", 51, "text", "Evaluation", "a2c"),
        _t4_source("2c4428f", "rl_portfolio_trading.ipynb", 55, "html", agent="a2c"),
        _t4_source("848a611", "rl_portfolio_trading.ipynb", 51, "text", "Evaluation", "a2c"),
    ]),
    ("A2C (retrained)", [
        _t4_source("2c4428f", "rl_portfolio_trading_phase2.ipynb", 40, "html", agent="a2c"),
        _t4_source("2808b3b", "rl_portfolio_trading_phase2.ipynb", 42, "html", agent="a2c"),
    ]),
    ("PPO", [
        _t4_source("2c4428f", "rl_portfolio_trading.ipynb", 51, "text", "Evaluation", "ppo"),
        _t4_source("2c4428f", "rl_portfolio_trading.ipynb", 56, "html", agent="ppo"),
        _t4_source("848a611", "rl_portfolio_trading.ipynb", 51, "text", "Evaluation", "ppo"),
    ]),
    ("PPO (retrained)", [
        _t4_source("2c4428f", "rl_portfolio_trading_phase2.ipynb", 41, "html", agent="ppo"),
        _t4_source("2808b3b", "rl_portfolio_trading_phase2.ipynb", 43, "html", agent="ppo"),
    ]),
    ("DDPG", [
        _t4_source("2c4428f", "rl_portfolio_trading.ipynb", 51, "text", "Evaluation", "ddpg"),
        _t4_source("2c4428f", "rl_portfolio_trading.ipynb", 57, "html", agent="ddpg"),
        _t4_source("848a611", "rl_portfolio_trading.ipynb", 51, "text", "Evaluation", "ddpg"),
    ]),
    ("DDPG (retrained)", [
        _t4_source("2c4428f", "rl_portfolio_trading_phase2.ipynb", 42, "html", agent="ddpg"),
        _t4_source("dbc9354", "rl_portfolio_trading_phase2.ipynb", 44, "html", agent="ddpg"),
    ]),
    ("TD3", [
        _t4_source("2c4428f", "rl_portfolio_trading.ipynb", 51, "text", "Evaluation", "td3"),
        _t4_source("2c4428f", "rl_portfolio_trading.ipynb", 58, "html", agent="td3"),
        _t4_source("848a611", "rl_portfolio_trading.ipynb", 61, "html", agent="td3"),
    ]),
    ("TD3 (retrained)", [
        _t4_source("2c4428f", "rl_portfolio_trading_phase2.ipynb", 43, "html", agent="td3"),
        _t4_source("dbc9354", "rl_portfolio_trading_phase2.ipynb", 45, "html", agent="td3"),
    ]),
    ("SAC", [
        _t4_source("2c4428f", "rl_portfolio_trading.ipynb", 51, "text", "Evaluation", "sac"),
        _t4_source("2c4428f", "rl_portfolio_trading.ipynb", 59, "html", agent="sac"),
        _t4_source("848a611", "rl_portfolio_trading.ipynb", 62, "html", agent="sac"),
    ]),
    ("SAC (retrained)", [
        _t4_source("2c4428f", "rl_portfolio_trading_phase2.ipynb", 44, "html", agent="sac"),
        _t4_source("dbc9354", "rl_portfolio_trading_phase2.ipynb", 46, "html", agent="sac"),
    ]),
]


def _source_values(reader: Reader, spec: dict, field: str) -> str | None:
    cell = reader.cell(spec["commit"], spec["path"], spec["cell"])
    if spec["format"] == "html":
        tables = _perf_tables(_html_text(cell))
        if not tables:
            raise RecordError(
                f"{spec['commit']}:{spec['path']} cell {spec['cell']} has no performance table")
        return tables[0].get(field)
    streams = _perf_from_streams(_stream_text(cell), spec.get("section"))
    agent = spec.get("agent")
    if not agent:
        raise RecordError(f"text source without agent: {spec}")
    return streams.get(agent, {}).get(field)


def _copy_record(reader: Reader, spec: dict, field: str, unit: str,
                 decimals: int) -> dict | None:
    raw = _source_values(reader, spec, field)
    if raw is None:
        return None
    value, source_decimals = _normalise(raw, unit)
    rounded = _rounded(value, decimals)
    return {
        "stored": raw,
        "stored_value": float(value),
        "stored_decimals": source_decimals,
        "rounded": _decimal_text(rounded),
        "rounds_to_printed": False,
        "source": {
            "commit": spec["commit"],
            "path": spec["path"],
            "cell": spec["cell"],
            "format": spec["format"],
            "field": field,
            "agent": spec.get("agent"),
            "section": spec.get("section"),
        },
    }


def _trace_table4(reader: Reader, cells: dict) -> dict:
    rows_out = []
    matches = 0
    k14_matches = 0
    mismatches = []
    k14_mismatches = []
    rounding_differences = []
    flat = {row["row"]: row["cells"] for row in cells["table4"]["rows"]}
    for row_index, (row_spec, sources) in enumerate(T4_SPECS):
        printed_cells = flat[row_spec]
        row_out = {"row": row_spec, "row_index": row_index,
                   "line": printed_cells[0]["line"], "cells": []}
        for column_index, printed_cell in enumerate(printed_cells):
            column = printed_cell["column"]
            field, unit = T4_FIELDS[column]
            printed = printed_cell["printed"]
            printed_dec = _printed_value(printed)
            decimals = printed_cell["decimals"]
            copies = [c for c in (_copy_record(reader, s, field, unit, decimals)
                                   for s in sources) if c is not None]
            if not copies:
                raise RecordError(f"no stored copy for Table 4 {row_spec}/{column}")
            for copy in copies:
                copy_rounded = Decimal(copy["rounded"])
                copy["rounds_to_printed"] = copy_rounded == Decimal(
                    printed.replace("\\%", "").strip())
            stored = copies[0]
            for copy in copies[1:]:
                if copy["stored_decimals"] > stored["stored_decimals"]:
                    stored = copy
            stored_rounded = Decimal(stored["rounded"])
            printed_decimal = Decimal(printed.replace("\\%", "").strip())
            match = stored_rounded == printed_decimal
            k14_match = any(c["rounds_to_printed"] for c in copies)
            if match:
                matches += 1
            if k14_match:
                k14_matches += 1
            diffs = []
            for copy in copies:
                if copy is stored:
                    continue
                copy_rounded = Decimal(copy["rounded"])
                if copy_rounded != stored_rounded:
                    diffs.append({
                        "stored": copy["stored"],
                        "rounded": copy["rounded"],
                        "rounds_to_printed": copy["rounds_to_printed"],
                        "source": copy["source"],
                    })
            record = {
                "cell_id": f"table4/{row_spec}/{column}",
                "row": row_spec,
                "row_index": row_index,
                "column": column,
                "column_index": column_index,
                "line": printed_cell["line"],
                "printed": printed,
                "printed_value": printed_dec,
                "printed_decimals": decimals,
                "unit": unit,
                "conversion": ("stored fraction x 100 = percent"
                               if unit == "percent" and not stored["stored"].endswith("%")
                               else "percent as printed" if unit == "percent"
                               else "unitless as printed"),
                "stored": stored["stored"],
                "stored_value": stored["stored_value"],
                "stored_decimals": stored["stored_decimals"],
                "stored_rounded": stored["rounded"],
                "source": stored["source"],
                "rounds_to_printed": match,
                "match": match,
                "k14_match": k14_match,
                "copies": copies,
                "rounding_differences": diffs,
            }
            if not match:
                mismatches.append({
                    "row": row_spec,
                    "column": column,
                    "printed": printed,
                    "stored": stored["stored"],
                    "stored_rounded": stored["rounded"],
                    "source": stored["source"],
                    "copy_that_matches": next(
                        (c["source"] for c in copies if c["rounds_to_printed"]), None),
                })
            if not k14_match:
                k14_mismatches.append({
                    "row": row_spec,
                    "column": column,
                    "printed": printed,
                    "stored": stored["stored"],
                })
            if diffs:
                rounding_differences.append({
                    "row": row_spec,
                    "column": column,
                    "printed": printed,
                    "differences": diffs,
                })
            row_out["cells"].append(record)
        rows_out.append(row_out)
    return {
        "label": cells["table4"]["label"],
        "line_range": cells["table4"]["line_range"],
        "columns": cells["table4"]["columns"],
        "rows": rows_out,
        "total": sum(len(r["cells"]) for r in rows_out),
        "match_count": matches,
        "k14_match_count": k14_matches,
        "mismatches": mismatches,
        "k14_mismatches": k14_mismatches,
        "rounding_differences": rounding_differences,
        "units": {
            "percent": "stored fraction x 100 (or the printed percent string); "
                       "printed cells are per cent to 2 decimals",
            "ratio": "unitless as printed",
        },
        "rule": ("stored = copy with the most decimals; match = that copy rounded "
                 "with decimal.ROUND_HALF_UP. k14_match = any stored copy rounds "
                 "to the printed value. The two counts differ only for TD3's "
                 "trained-once drawdown."),
    }


# ---------------------------------------------------------------------------
# Table 3 trace


def _ret_df_table(reader: Reader) -> tuple[dict[str, dict[str, str]], dict]:
    commit, path, index = "e2c342b", "LSTM_prediction.ipynb", 48
    cell = reader.cell(commit, path, index)
    tables = _html_tables(_html_text(cell))
    if not tables:
        raise RecordError("e2c342b:LSTM_prediction.ipynb cell 48 has no ret_df table")
    table = tables[0]
    header = [text for _, text in table[0]]
    models: dict[str, dict[str, str]] = {}
    for row in table[1:]:
        values = [text for _, text in row]
        if len(values) != len(header):
            continue
        record = dict(zip(header, values))
        models[record.get("model_name", "")] = record
    source = {
        "commit": commit,
        "path": path,
        "cell": index,
        "format": "html",
        "row_count": len(models),
        "columns": header,
        "blob": reader.blob_id(commit, path),
    }
    return models, source


def _trace_table3(reader: Reader, cells: dict) -> dict:
    models, source = _ret_df_table(reader)
    rows_out = []
    matches = 0
    mismatches = []
    flat = {row["row"]: row["cells"] for row in cells["table3"]["rows"]}
    for row_index, (row_name, printed_cells) in enumerate(flat.items()):
        model_name = TABLE3_MODELS[row_name]
        model = models.get(model_name)
        if model is None:
            raise RecordError(f"ret_df has no {model_name} for row {row_name}")
        row_out = {"row": row_name, "row_index": row_index,
                   "line": printed_cells[0]["line"], "model_name": model_name,
                   "cells": []}
        for column_index, printed_cell in enumerate(printed_cells):
            column = printed_cell["column"]
            field, scale = TABLE3_FIELDS[column]
            printed = printed_cell["printed"]
            decimals = printed_cell["decimals"]
            raw = model[field]
            value = Decimal(raw) * Decimal(scale)
            rounded = _rounded(value, decimals)
            printed_decimal = Decimal(printed.replace("\\%", "").strip())
            match = rounded == printed_decimal
            if match:
                matches += 1
            else:
                mismatches.append({"row": row_name, "column": column,
                                   "printed": printed, "stored": raw,
                                   "stored_rounded": _decimal_text(rounded)})
            row_out["cells"].append({
                "cell_id": f"table3/{row_name}/{column}",
                "row": row_name,
                "row_index": row_index,
                "column": column,
                "column_index": column_index,
                "line": printed_cell["line"],
                "printed": printed,
                "printed_value": _printed_value(printed),
                "printed_decimals": decimals,
                "stored": raw,
                "stored_value": float(value),
                "scale": scale,
                "unit": "printed_metric",
                "conversion": ("ret_df value x 10^6 = printed integer"
                               if scale == 10**6 else "ret_df value as printed"),
                "stored_rounded": _decimal_text(rounded),
                "source": {"commit": source["commit"], "path": source["path"],
                           "cell": source["cell"], "format": source["format"],
                           "field": field, "model_name": model_name},
                "rounds_to_printed": match,
                "match": match,
            })
        rows_out.append(row_out)
    return {
        "label": cells["table3"]["label"],
        "line_range": cells["table3"]["line_range"],
        "columns": cells["table3"]["columns"],
        "rows": rows_out,
        "total": sum(len(r["cells"]) for r in rows_out),
        "match_count": matches,
        "mismatches": mismatches,
        "source": source,
        "row_mapping": TABLE3_MODELS,
        "unmapped_models": [
            {"model_name": "lstm_8",
             "why": "ret_df stores 10 models; v1's Table 3 has 9 rows and "
                    "lstm_8's metrics match none of them"},
        ],
        "units": {
            "loss/mae/mape/val": "ret_df value as printed",
            "mse/mse_val": "ret_df value x 10^6 = printed integer",
        },
        "rule": ("stored = ret_df cell 48 (six decimals); MSE columns are "
                 "multiplied by 10^6; rounded with decimal.ROUND_HALF_UP."),
    }


# ---------------------------------------------------------------------------
# Section 5.2 scan rule


def _scan_ddpg_retrained(reader: Reader) -> dict:
    rule = reader.inputs["scan_rule"]
    paths = rule["paths"]
    expected = set(rule["expected_distinct_blobs"])
    candidates: dict[str, set[str]] = {}
    for path in paths:
        log = _git(reader.repo, "log", "--format=%H", "HEAD", "--", path).decode().split()
        for commit in log:
            try:
                blob_id = reader.blob_id(commit, path)
            except RecordError:
                continue
            candidates.setdefault(blob_id, set()).add(path)
    found: list[dict] = []
    found_blobs: set[str] = set()
    for blob_id in sorted(candidates):
        try:
            notebook = json.loads(reader.blob(blob_id))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        for index, cell in enumerate(notebook.get("cells", [])):
            text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _cell_text(cell)))
            annual = re.search(r"Annual return\s+(29\.823%|0\.29823)(?![\d.])", text)
            if not annual:
                continue
            mdd = re.search(r"Max drawdown\s+(-?[0-9.]+%?)", text)
            raw_mdd = mdd.group(1) if mdd else None
            mdd_value = None
            if raw_mdd is not None:
                mdd_value = float(raw_mdd.rstrip("%")) if raw_mdd.endswith("%") else float(raw_mdd) * 100
            found_blobs.add(blob_id)
            found.append({
                "blob": blob_id,
                "paths": sorted(candidates[blob_id]),
                "cell": index,
                "annual_return": annual.group(1),
                "max_drawdown": raw_mdd,
                "max_drawdown_percent": mdd_value,
                "checkpoint_path_only": candidates[blob_id] == {paths[1]},
                "notebook_path": paths[0] in candidates[blob_id],
            })
    distinct = sorted(found_blobs)
    notebook_only = [b for b in distinct
                     if any(f["blob"] == b and f["notebook_path"] for f in found)]
    checkpoint_only = [b for b in distinct
                       if any(f["blob"] == b and f["checkpoint_path_only"] for f in found)]
    return {
        "rule": rule["description"],
        "paths": paths,
        "candidate_distinct_blobs": len(candidates),
        "expected_blobs": sorted(expected),
        "found_blobs": distinct,
        "found_count": len(distinct),
        "expected_count": rule["expected_count"],
        "notebook_path_blobs": sorted(notebook_only),
        "checkpoint_path_only_blobs": sorted(checkpoint_only),
        "matches_expected": set(distinct) == expected,
        "found": found,
    }


# ---------------------------------------------------------------------------
# Session history


SESSION_SPECS = [
    {"id": "S1", "commit": "c31b3c8", "path": "rl_portfolio_trading.ipynb",
     "scheme": "once-trained", "cells": [("text", 62, None)],
     "valid_agents": ["a2c", "ppo", "ddpg", "td3", "sac"]},
    {"id": "S2", "commit": "7d56c53", "path": "rl_portfolio_trading.ipynb",
     "scheme": "once-trained", "cells": [("text", 57, None)],
     "valid_agents": ["a2c", "ppo", "ddpg", "td3", "sac"]},
    {"id": "S3", "commit": "6ce8688", "path": "rl_portfolio_trading.ipynb",
     "scheme": "once-trained", "cells": [("text", 43, "Evaluation")],
     "valid_agents": ["a2c", "ppo"]},
    {"id": "S4", "commit": "ea8ef30", "path": "rl_portfolio_trading.ipynb",
     "scheme": "once-trained", "cells": [("html", 61, None)],
     "valid_agents": ["ddpg"]},
    {"id": "S5", "commit": "3b608ce", "path": "rl_portfolio_trading.ipynb",
     "scheme": "once-trained", "cells": [("html", i, None) for i in range(60, 65)],
     "valid_agents": ["a2c", "ppo"],
     "note": "DDPG, TD3 and SAC are an identical stale artefact (31.534%) and are excluded."},
    {"id": "S6", "commit": "848a611", "path": "rl_portfolio_trading.ipynb",
     "scheme": "once-trained",
     "cells": [("text", 51, "Evaluation"), ("html", 61, None), ("html", 62, None)],
     "valid_agents": ["a2c", "ppo", "ddpg", "td3", "sac"],
     "note": "The reported session; the same outputs are re-saved at b4fab52, 53c716b and 2c4428f."},
    {"id": "RS1", "commit": "5398214", "path": "rl_portfolio_trading_phase2.ipynb",
     "scheme": "rolling", "cells": [("html", 40, None)], "valid_agents": []},
    {"id": "RS2", "commit": "8746de5", "path": "rl_portfolio_trading_phase2.ipynb",
     "scheme": "rolling", "cells": [("html", 42, None)], "valid_agents": []},
    {"id": "RS3", "commit": "ff600b1", "path": "rl_portfolio_trading_phase2.ipynb",
     "scheme": "rolling", "cells": [("html", 43, None)], "valid_agents": []},
    {"id": "RS4", "commit": "cb01533", "path": "rl_portfolio_trading_phase2.ipynb",
     "scheme": "rolling", "cells": [("html", i, None) for i in range(45, 50)],
     "valid_agents": []},
    {"id": "RS5", "commit": "ea8ef30", "path": "rl_portfolio_trading_phase2.ipynb",
     "scheme": "rolling", "cells": [("html", i, None) for i in range(46, 51)],
     "valid_agents": []},
    {"id": "RS6", "commit": "b4fab52", "path": "rl_portfolio_trading_phase2.ipynb",
     "scheme": "rolling", "cells": [("html", i, None) for i in range(50, 55)],
     "valid_agents": [],
     "note": "Only the DDPG result is new; A2C, PPO, TD3 and SAC repeat RS5's stored values."},
    {"id": "RS7", "commit": "0384ee7", "path": "rl_portfolio_trading_phase2.ipynb",
     "scheme": "rolling", "cells": [("html", 44, None), ("html", 45, None)],
     "valid_agents": []},
    {"id": "RS8", "commit": "dbc9354", "path": "rl_portfolio_trading_phase2.ipynb",
     "scheme": "rolling", "cells": [("html", i, None) for i in range(42, 47)],
     "valid_agents": []},
    {"id": "RS9", "commit": "2808b3b", "path": "rl_portfolio_trading_phase2.ipynb",
     "scheme": "rolling", "cells": [("html", i, None) for i in range(42, 47)],
     "valid_agents": [],
     "note": "DDPG, TD3 and SAC repeat RS8's stored values; A2C and PPO are re-runs."},
]


def _session_agents(reader: Reader, spec: dict) -> list[dict]:
    found: dict[str, dict] = {}
    for fmt, index, section in spec["cells"]:
        cell = reader.cell(spec["commit"], spec["path"], index)
        if fmt == "text":
            streams = _perf_from_streams(_stream_text(cell), section)
            for agent, values in streams.items():
                if agent not in AGENTS:
                    continue
                found[agent] = {
                    "agent": agent,
                    "annual_return": values.get("Annual return"),
                    "annual_return_percent": (
                        float(values["Annual return"]) * 100
                        if values.get("Annual return") and
                        not values["Annual return"].endswith("%") else
                        float(values["Annual return"].rstrip("%"))
                        if values.get("Annual return") else None),
                    "cumulative_return": values.get("Cumulative returns"),
                    "sharpe": values.get("Sharpe ratio"),
                    "max_drawdown": values.get("Max drawdown"),
                    "cell": index,
                    "format": "text_stream",
                }
        else:
            tables = _perf_tables(_html_text(cell))
            if not tables:
                raise RecordError(
                    f"{spec['commit']}:{spec['path']} cell {index} has no tear sheet")
            values = tables[0]
            agent = _agent_from_source(cell)
            if agent is None:
                raise RecordError(
                    f"{spec['commit']}:{spec['path']} cell {index} names no df_value key")
            ann = values.get("Annual return")
            found[agent] = {
                "agent": agent,
                "annual_return": ann,
                "annual_return_percent": (
                    float(ann.rstrip("%")) if ann else None),
                "cumulative_return": values.get("Cumulative returns"),
                "sharpe": values.get("Sharpe ratio"),
                "max_drawdown": values.get("Max drawdown"),
                "cell": index,
                "format": "html_tear_sheet",
            }
    return [found[a] for a in AGENTS if a in found]


def _ddpg_kwargs(reader: Reader, spec: dict) -> dict | None:
    for index, cell in enumerate(reader.cells(spec["commit"], spec["path"])):
        source = "".join(cell.get("source", []))
        if not re.search(r"get_model\(\s*['\"]ddpg['\"]", source):
            continue
        text = _stream_text(cell)
        first = text.splitlines()[0].strip() if text.splitlines() else ""
        try:
            kwargs = ast.literal_eval(first)
        except (ValueError, SyntaxError):
            kwargs = None
        if isinstance(kwargs, dict):
            return {
                "agent": "ddpg",
                "cell": index,
                "kwargs": kwargs,
                "printed_string": first,
                "source": {"commit": spec["commit"], "path": spec["path"],
                           "blob": reader.blob_id(spec["commit"], spec["path"]),
                           "cell": index},
            }
    return None


def _history(reader: Reader) -> tuple[dict, dict]:
    sessions = []
    for spec in SESSION_SPECS:
        agents = _session_agents(reader, spec)
        session = {
            "id": spec["id"],
            "commit": spec["commit"],
            "path": spec["path"],
            "blob": reader.blob_id(spec["commit"], spec["path"]),
            "scheme": spec["scheme"],
            "cells": [index for _, index, _ in spec["cells"]],
            "agents": agents,
            "valid_agents": spec["valid_agents"],
            "ddpg_kwargs": _ddpg_kwargs(reader, spec),
        }
        if "note" in spec:
            session["note"] = spec["note"]
        sessions.append(session)

    # One-pass DDPG (0384ee7): code cells 33-34 set total_timesteps=1; the
    # tear sheets 44 (DDPG) and 45 (TD3) follow them by execution order.
    one_pass_cells = reader.cells("0384ee7", "rl_portfolio_trading_phase2.ipynb")
    one_pass_sources = {}
    for index in (33, 34):
        source = "".join(one_pass_cells[index].get("source", []))
        one_pass_sources[str(index)] = {
            "total_timesteps_1": "total_timesteps=1" in source,
            "source": source.strip().splitlines()[-1] if source.strip() else "",
        }
    one_pass_rows = {}
    for index in (44, 45):
        tables = _perf_tables(_html_text(one_pass_cells[index]))
        if not tables:
            raise RecordError(f"0384ee7 cell {index} has no tear sheet")
        one_pass_rows[index] = tables[0]
    one_pass_ddpg = {
        "annual_return": one_pass_rows[44].get("Annual return"),
        "cumulative_return": one_pass_rows[44].get("Cumulative returns"),
        "sharpe": one_pass_rows[44].get("Sharpe ratio"),
        "max_drawdown": one_pass_rows[44].get("Max drawdown"),
        "source": {"commit": "0384ee7", "path": "rl_portfolio_trading_phase2.ipynb",
                   "blob": reader.blob_id("0384ee7", "rl_portfolio_trading_phase2.ipynb"),
                   "cell": 44},
        "td3_tear_sheet": {
            "annual_return": one_pass_rows[45].get("Annual return"),
            "sharpe": one_pass_rows[45].get("Sharpe ratio"),
            "cell": 45,
        },
        "code_cells": one_pass_sources,
        "attribution": ("The tear sheets in cells 44 and 45 follow the two "
                        "total_timesteps=1 fits in cells 33 and 34 by execution "
                        "order; the attribution to those fits rests on execution "
                        "order."),
    }

    # The 80-step SAC trial (aff8a54).
    sac_cells = reader.cells("aff8a54", "FinRL_stock_trading_NeurIPS_2018.ipynb")
    sac_source = "".join(sac_cells[55].get("source", []))
    sac_tables = _perf_tables(_html_text(sac_cells[74]))
    if not sac_tables:
        raise RecordError("aff8a54 cell 74 has no tear sheet")
    sac_80 = {
        "annual_return": sac_tables[0].get("Annual return"),
        "cumulative_return": sac_tables[0].get("Cumulative returns"),
        "sharpe": sac_tables[0].get("Sharpe ratio"),
        "max_drawdown": sac_tables[0].get("Max drawdown"),
        "total_timesteps_80": "total_timesteps=80" in sac_source,
        "source": {"commit": "aff8a54",
                   "path": "FinRL_stock_trading_NeurIPS_2018.ipynb",
                   "blob": reader.blob_id("aff8a54",
                                          "FinRL_stock_trading_NeurIPS_2018.ipynb"),
                   "cells": {"trial": 55, "prediction": 65, "tear_sheet": 74}},
    }

    readme = reader.blob(reader.blob_id("2c4428f", "README.md")).decode("utf-8")
    readme_line = readme.splitlines()[1]

    # S6 is re-saved at 2c4428f; its cell 51 stream is the six-decimal copy of
    # all five agents.  Section 7.6's most-decimals rule makes it the stored
    # value where S6's own tear sheets print two decimals (TD3 and SAC).
    s6_cell = reader.cell("2c4428f", "rl_portfolio_trading.ipynb", 51)
    s6_streams = _perf_from_streams(_stream_text(s6_cell), "Evaluation")
    six_decimal_s6 = {}
    for agent in AGENTS:
        values = s6_streams.get(agent)
        if not values:
            continue
        six_decimal_s6[agent] = {
            "annual_return": values.get("Annual return"),
            "cumulative_return": values.get("Cumulative returns"),
            "sharpe": values.get("Sharpe ratio"),
            "max_drawdown": values.get("Max drawdown"),
            "source": {"commit": "2c4428f", "path": "rl_portfolio_trading.ipynb",
                       "blob": reader.blob_id("2c4428f", "rl_portfolio_trading.ipynb"),
                       "cell": 51, "format": "text_stream"},
        }

    return {
        "sessions": sessions,
        "one_pass_ddpg": one_pass_ddpg,
        "sac_80": sac_80,
        "readme": {
            "commit": "2c4428f",
            "path": "README.md",
            "blob": reader.blob_id("2c4428f", "README.md"),
            "line": 2,
            "text": readme_line,
        },
        "six_decimal_session_copy": {
            "session": "S6",
            "why": ("S6's tear sheets print TD3 and SAC to two decimals; the "
                    "same session re-saved at 2c4428f prints cell 51 to six "
                    "decimals for all five agents"),
            "agents": six_decimal_s6,
        },
    }


def _sample_variance(values: list[float]) -> float | None:
    if len(values) < 2:
        return None
    mean = sum(values) / len(values)
    return sum((x - mean) ** 2 for x in values) / (len(values) - 1)


def _per_period(annualised: float) -> float:
    return annualised / math.sqrt(252.0)


def _trial_counts(history: dict) -> dict:
    per_agent_valid: dict[str, list[dict]] = {a: [] for a in AGENTS}
    for session in history["sessions"]:
        if session["scheme"] != "once-trained":
            continue
        for record in session["agents"]:
            if record["agent"] in session["valid_agents"]:
                per_agent_valid[record["agent"]].append({
                    "session": session["id"],
                    "agent": record["agent"],
                    "annual_return": record["annual_return"],
                    "annual_return_percent": record["annual_return_percent"],
                    "sharpe": record["sharpe"],
                })
    valid_once = {a: list(per_agent_valid[a]) for a in AGENTS}
    sac = history["sac_80"]
    per_agent_valid["sac"].append({
        "session": "80-step SAC trial",
        "agent": "sac",
        "annual_return": sac["annual_return"],
        "annual_return_percent": (
            float(sac["annual_return"].rstrip("%")) if sac["annual_return"] else None),
        "sharpe": sac["sharpe"],
    })
    per_agent_counts = {a: len(per_agent_valid[a]) for a in AGENTS}
    once_total = sum(per_agent_counts.values())

    rolling_records = []
    for session in history["sessions"]:
        if session["scheme"] != "rolling":
            continue
        for record in session["agents"]:
            rolling_records.append({
                "session": session["id"],
                "agent": record["agent"],
                "annual_return": record["annual_return"],
                "annual_return_percent": record["annual_return_percent"],
                "sharpe": record["sharpe"],
                "max_drawdown": record["max_drawdown"],
            })
    seen: dict[tuple, dict] = {}
    repeats = []
    distinct = []
    for record in rolling_records:
        key = (record["agent"], record["annual_return"], record["sharpe"])
        if key in seen:
            repeats.append({"session": record["session"], "agent": record["agent"],
                            "annual_return": record["annual_return"],
                            "sharpe": record["sharpe"],
                            "duplicate_of": seen[key]["session"]})
        else:
            seen[key] = record
            distinct.append(record)

    lstm = [
        {"row": "LSTM", "annual_return": "16.985%", "sharpe": "1.19"},
        {"row": "LSTM (leveraged)", "annual_return": "34.245%", "sharpe": "1.19"},
    ]
    scored_total = once_total + len(distinct) + len(lstm)

    var3 = {}
    for agent in AGENTS:
        annual = [float(r["sharpe"]) for r in valid_once[agent] if r.get("sharpe")]
        per_period = [_per_period(x) for x in annual]
        var3[agent] = {
            "n": len(per_period),
            "annualised_sharpes": annual,
            "per_period_variance": _sample_variance(per_period),
            "session_ids": [r["session"] for r in valid_once[agent]],
        }
    six = (history.get("six_decimal_session_copy") or {}).get("agents", {})
    var4_inputs = []
    for agent in AGENTS:
        for record in valid_once[agent]:
            sharpe = record["sharpe"]
            source = "session"
            if record["session"] == "S6" and agent in six:
                sharpe = six[agent]["sharpe"]
                source = "2c4428f:rl_portfolio_trading.ipynb cell 51 (six decimals)"
            if not sharpe:
                continue
            var4_inputs.append({
                "session": record["session"],
                "agent": agent,
                "sharpe": sharpe,
                "source": source,
            })
    all_annual = [float(r["sharpe"]) for r in var4_inputs]
    all_per_period = [_per_period(x) for x in all_annual]
    var4 = {
        "n": len(all_per_period),
        "annualised_sharpes": all_annual,
        "per_period_variance": _sample_variance(all_per_period),
        "inputs": var4_inputs,
        "note": ("the 20 valid once-trained agent-session results, excluding the "
                 "80-step SAC trial; S6 TD3 and SAC use the six-decimal 2c4428f "
                 "copy because S6's tear sheets print two decimals"),
    }
    return {
        "per_agent_valid_once_trained": per_agent_counts,
        "once_trained_details": per_agent_valid,
        "once_trained_total": once_total,
        "rolling_raw_count": len(rolling_records),
        "rolling_distinct_count": len(distinct),
        "rolling_repeats": repeats,
        "rolling_distinct": distinct,
        "lstm_count": len(lstm),
        "lstm": lstm,
        "scored_total": scored_total,
        "n_grid": N_GRID,
        "n_markers": N_MARKERS,
        "variances": {
            "T": 504,
            "per_period_conversion": "annualised Sharpe / sqrt(252)",
            "var1": 1.0 / 504.0,
            "var3": var3,
            "var4": var4,
        },
        "statement": ("N = 21 counts the 20 valid once-trained agent-session results "
                      "plus the 80-step SAC trial; N = 46 counts 21 once-trained, 23 "
                      "distinct rolling and 2 LSTM results. RS9's DDPG, TD3 and SAC "
                      "repeat RS8's, and RS6's A2C, PPO, TD3 and SAC repeat RS5's."),
    }


# ---------------------------------------------------------------------------
# Reference points and the D11 cap


def _references(reader: Reader, history: dict) -> tuple[dict, dict]:
    # SPY from 848a611 cell 52.
    spy_cell = reader.cell("848a611", "rl_portfolio_trading.ipynb", 52)
    spy_text = _stream_text(spy_cell)
    spy_segment = spy_text.split("Evaluation Period Perf")[-1]
    spy = {m.group(1): m.group(2) for m in _STAT_RE.finditer(spy_segment)}
    spy_source = "".join(spy_cell.get("source", []))
    spy_ref = {
        "annual_return": spy.get("Annual return"),
        "cumulative_return": spy.get("Cumulative returns"),
        "sharpe": spy.get("Sharpe ratio"),
        "max_drawdown": spy.get("Max drawdown"),
        "skew": spy.get("Skew"),
        "kurtosis": spy.get("Kurtosis"),
        "get_baseline_spy_calls": spy_source.count('get_baseline(ticker="SPY"'),
        "source": {"commit": "848a611", "path": "rl_portfolio_trading.ipynb",
                   "blob": reader.blob_id("848a611", "rl_portfolio_trading.ipynb"),
                   "cell": 52, "format": "text_stream"},
    }

    # Cell 48 state vectors: provenance only, never prices (D11).
    state_cell = reader.cell("2c4428f", "rl_portfolio_trading.ipynb", 48)
    state_records = []
    for index, out in enumerate(state_cell.get("outputs", []) or []):
        text = "".join(out.get("text", ""))
        if not text.strip():
            continue
        states = [line.strip() for line in text.splitlines()
                  if line.strip().startswith("[")]
        state_records.append({
            "blob": reader.blob_id("2c4428f", "rl_portfolio_trading.ipynb"),
            "cell": 48,
            "output_index": index,
            "sha256": _sha256(text.encode("utf-8")),
            "printed_length": len(text),
            "state_count": len(states),
            "state_sha256": [_sha256(line.encode("utf-8")) for line in states],
            "chosen_for_references": False,
        })
    # The last five outputs are the five evaluation predictions; the first of
    # them (len - 5) prints the final state and then the initial state.
    chosen_index = max(0, len(state_records) - 5)
    if state_records:
        state_records[chosen_index]["chosen_for_references"] = True
        chosen_text = "".join(state_cell["outputs"][
            state_records[chosen_index]["output_index"]].get("text", ""))
        lines = [line.strip() for line in chosen_text.splitlines()
                 if line.strip().startswith("[")]
        states = [ast.literal_eval(line) for line in lines]
        final_prices = [float(v) for v in states[0][1:21]]
        initial_prices = [float(v) for v in states[-1][1:21]]
        if len(final_prices) != 20 or len(initial_prices) != 20:
            raise RecordError("cell 48 state vector does not hold 20 closes")
    else:
        raise RecordError("2c4428f cell 48 stores no state vector")

    relatives = [final / initial for initial, final in zip(initial_prices, final_prices)]
    one_over_n_cum = sum(relatives) / len(relatives) - 1.0
    basket_cum = sum(final_prices) / sum(initial_prices) - 1.0
    exponent = 252.0 / 505.0
    one_over_n = {
        "cumulative_return": one_over_n_cum,
        "annual_return": (1.0 + one_over_n_cum) ** exponent - 1.0,
        "sharpe": None,
        "max_drawdown": None,
        "unavailable_reason": ("no stored daily 1/N series; only the "
                               "2019-01-02 and 2020-12-31 state-vector closes "
                               "are committed, so Sharpe and MDD are not "
                               "computable and no proxy is substituted"),
        "exponent": "252/505",
        "source": {"blob": reader.blob_id("2c4428f", "rl_portfolio_trading.ipynb"),
                   "cell": 48, "output_index": state_records[chosen_index]["output_index"]},
    }
    basket = {
        "cumulative_return": basket_cum,
        "annual_return": (1.0 + basket_cum) ** exponent - 1.0,
        "sharpe": None,
        "max_drawdown": None,
        "unavailable_reason": ("no stored daily 100-share-basket series; only "
                               "the two state-vector closes are committed, so "
                               "Sharpe and MDD are not computable and no proxy "
                               "is substituted"),
        "exponent": "252/505",
        "shares_each": 100,
        "source": {"blob": reader.blob_id("2c4428f", "rl_portfolio_trading.ipynb"),
                   "cell": 48, "output_index": state_records[chosen_index]["output_index"]},
    }
    # D11: publish only AMZN, NVDA, the basket total and AMZN's share.
    # The registration's records put AMZN and NVDA at vector positions 2 and
    # 13 of the evaluation state; the values are checked against D11 below.
    amzn_usd = 100.0 * initial_prices[2]
    nvda_usd = 100.0 * initial_prices[13]
    basket_usd = 100.0 * sum(initial_prices)
    cap = {
        "amzn_usd": round(amzn_usd, 2),
        "nvda_usd": round(nvda_usd, 2),
        "basket_usd": round(basket_usd, 2),
        "amzn_share": round(amzn_usd / basket_usd, 3),
        "shares_each": 100,
        "note": ("D11 publishes only these values; no other per-ticker value "
                 "or price is written to any output, history.json included."),
    }
    one_pass = history["one_pass_ddpg"]
    refs = {
        "spy": spy_ref,
        "one_over_n": one_over_n,
        "basket_100_shares_each": basket,
        "cash": {
            "cumulative_return": 0.0,
            "annual_return": 0.0,
            "sharpe": None,
            "max_drawdown": None,
            "unavailable_reason": ("cash is a constant anchor; with no daily "
                                   "cash series a Sharpe ratio and maximum "
                                   "drawdown are undefined, and no proxy is "
                                   "substituted"),
        },
        "one_pass_ddpg": {
            "annual_return": one_pass["annual_return"],
            "cumulative_return": one_pass["cumulative_return"],
            "sharpe": one_pass["sharpe"],
            "max_drawdown": one_pass["max_drawdown"],
            "source": one_pass["source"],
        },
        "cap": cap,
    }
    return refs, {"state_vectors": state_records}


def _var2(repo_root: str | Path) -> dict:
    path = Path(repo_root) / "reports/r0-wang-zhang-2026/evidence/summary.json"
    summary = _load_json(path)
    setup = summary["per_setup"]["share-no-rule"]
    out = {}
    for agent in AGENTS:
        annual = [float(x) for x in setup[agent]["sharpe"]["values"]]
        per_period = [_per_period(x) for x in annual]
        out[agent] = {
            "n": len(per_period),
            "annualised_sharpes": annual,
            "per_period_variance": _sample_variance(per_period),
        }
    return {
        "source": "reports/r0-wang-zhang-2026/evidence/summary.json",
        "key": "per_setup.share-no-rule.<agent>.sharpe.values",
        "per_agent": out,
    }


# ---------------------------------------------------------------------------
# Known-item checks


def _checks(tables: dict, scan: dict, history: dict, trials: dict,
            refs: dict, state: dict) -> dict:
    sessions = {s["id"]: s for s in history["sessions"]}

    def ddpg(session_id: str) -> dict | None:
        for record in sessions[session_id]["agents"]:
            if record["agent"] == "ddpg":
                return record
        return None

    k16 = []
    for session_id in ("S1", "S2", "S4", "S6"):
        record = ddpg(session_id)
        if record is not None:
            k16.append({"session": session_id, "sharpe": record["sharpe"]})
    k15 = {
        "ddpg_annual_return": {
            sid: (ddpg(sid) or {}).get("annual_return")
            for sid in ("S1", "S2", "S4", "S6")},
        "ddpg_kwargs": {
            sid: (sessions[sid].get("ddpg_kwargs") or {}).get("kwargs")
            for sid in ("S1", "S2", "S3", "S4", "S5", "S6")},
        "one_pass_ddpg": history["one_pass_ddpg"]["annual_return"],
        "one_pass_sharpe": history["one_pass_ddpg"]["sharpe"],
    }
    k17 = {
        "spy": {k: refs["spy"][k] for k in
                ("annual_return", "cumulative_return", "sharpe", "max_drawdown")},
        "one_over_n_cumulative": refs["one_over_n"]["cumulative_return"],
        "one_over_n_annual": refs["one_over_n"]["annual_return"],
        "basket_cumulative": refs["basket_100_shares_each"]["cumulative_return"],
        "basket_annual": refs["basket_100_shares_each"]["annual_return"],
    }
    k14 = {
        "table4_match_count": tables["table4"]["match_count"],
        "table4_k14_match_count": tables["table4"]["k14_match_count"],
        "table4_mismatches": tables["table4"]["mismatches"],
        "table4_k14_mismatches": tables["table4"]["k14_mismatches"],
        "table3_match_count": tables["table3"]["match_count"],
        "table3_mismatches": tables["table3"]["mismatches"],
        "ddpg_retrained_scan_count": scan["found_count"],
        "ddpg_retrained_scan_matches_expected": scan["matches_expected"],
    }
    conflict = None
    if tables["table4"]["match_count"] != tables["table4"]["k14_match_count"]:
        conflict = {
            "registration_section": "7.6, first bullet (trained-once drawdown from cell 51 at six decimals)",
            "known_item": "K14: 71 of 72 Table 4 cells match; the only mismatch is DDPG (retrained) MDD",
            "literal_six_decimal_count": tables["table4"]["match_count"],
            "k14_any_copy_count": tables["table4"]["k14_match_count"],
            "cause": ("TD3 trained-once MDD: six-decimal stream stores -0.252347 "
                      "(-25.2347%), which rounds to -25.23%; the three-decimal "
                      "tear sheet stores -25.235%, which rounds to v1's -25.24%."),
            "resolution": ("the registered most-decimals rule is unchanged; both "
                           "readings are reported and the paper distinguishes this "
                           "precision mismatch from the DDPG (retrained) factual "
                           "erratum"),
        }
    return {
        "K14": k14,
        "K15": k15,
        "K16": {"ddpg_session_sharpes": k16},
        "K17": k17,
        "trials": {
            "per_agent": trials["per_agent_valid_once_trained"],
            "once_trained_total": trials["once_trained_total"],
            "rolling_raw": trials["rolling_raw_count"],
            "rolling_distinct": trials["rolling_distinct_count"],
            "scored_total": trials["scored_total"],
        },
        "readme_line": history["readme"]["text"],
        "section_7_6_conflict": conflict,
        "facts_available_at": {
            "C60": "facts.C60; references.spy",
            "C61": "facts.C61.alpha_beta_cells; parent computes the arithmetic",
            "C70": "facts.C70; tables.table4; ddpg_retrained_scan",
            "C85": "facts.C85; history.sessions[*].ddpg_kwargs",
            "TD3_precision": "facts.TD3_drawdown_precision",
        },
        "state_vector_provenance_only": len(state["state_vectors"]),
    }


def _c85(reader: Reader, history: dict) -> dict:
    sessions = {s["id"]: s for s in history["sessions"]}
    s5 = (sessions["S5"].get("ddpg_kwargs") or {}).get("kwargs")
    s6 = (sessions["S6"].get("ddpg_kwargs") or {}).get("kwargs")
    diff = {}
    common = {}
    if s5 and s6:
        for key in sorted(set(s5) | set(s6)):
            if s5.get(key) == s6.get(key):
                common[key] = s5.get(key)
            else:
                diff[key] = {"S5": s5.get(key), "S6": s6.get(key)}
    only_buffer = set(diff) == {"buffer_size"}

    path = "rl_portfolio_trading_phase2.ipynb"
    cells = reader.cells("2c4428f", path)
    source_cells = {}
    params = None
    slices = None
    loop_reuses_kwargs = False
    only_initial_amount_changes = False
    for index, cell in enumerate(cells):
        source = "".join(cell.get("source", []))
        if "DDPG_PARAMS" in source and "=" in source:
            match = re.search(r"DDPG_PARAMS\s*=\s*(\{.*?\})", source, re.DOTALL)
            if match:
                try:
                    params = ast.literal_eval(match.group(1))
                except (ValueError, SyntaxError):
                    params = None
                source_cells["ddpg_params"] = index
        if "def train_and_predict" in source:
            source_cells["train_and_predict"] = index
            loop_reuses_kwargs = ("model_kwargs" in source
                                  and "model_kwargs =" not in source
                                  and source.count("model_kwargs") >= 2)
            only_initial_amount_changes = (
                "rolling_env_params['initial_amount']" in source
                and "rolling_env_params[" not in source.replace(
                    "rolling_env_params['initial_amount']", ""))
        if "def rolling_predict" in source:
            source_cells["rolling_predict"] = index
        if "predict_start_date" in source and "predict_start_date" in source.split("=")[0]:
            match = re.search(r"predict_start_date\s*=\s*(\[[^]]*\])", source)
            if match:
                try:
                    slices = ast.literal_eval(match.group(1))
                except (ValueError, SyntaxError):
                    slices = None
                source_cells["slices"] = index
        if 'train_and_predict("ddpg"' in source:
            source_cells["ddpg_call"] = index
    one_configuration = bool(
        params is not None
        and loop_reuses_kwargs
        and only_initial_amount_changes
        and slices is not None
        and len(slices) == 2
    )
    supported = bool(only_buffer and one_configuration)
    return {
        "claim": ("DDPG is difficult to tune to a suitable configuration for "
                  "every retraining window"),
        "supported": supported,
        "printed_kwargs": {"S5": s5, "S6": s6},
        "only_buffer_size_differs": only_buffer,
        "different_keys": diff,
        "common_values": common,
        "retraining_one_configuration": one_configuration,
        "retraining_ddpg_params": params,
        "retraining_slices": slices,
        "retraining_loop_reuses_model_kwargs": loop_reuses_kwargs,
        "retraining_only_initial_amount_changes": only_initial_amount_changes,
        "retraining_source_cells": source_cells,
        "source": {"commit": "2c4428f", "path": path,
                   "blob": reader.blob_id("2c4428f", path)},
        "classification": (
            "supported: the printed once-trained DDPG kwargs differ only in "
            "buffer_size (100000 -> 10000), and the phase-2 source defines "
            "DDPG_PARAMS once and passes that same model_kwargs to both "
            "retraining slices; only initial_amount is updated between slices"
            if supported else
            "not supported by the printed kwargs and source cells inspected"),
        "available_at": "facts.C85 and history.sessions[*].ddpg_kwargs",
    }


def _facts(tables: dict, history: dict, scan: dict, refs: dict,
           reader: Reader) -> dict:
    rows = {r["row"]: r for r in tables["table4"]["rows"]}

    def cell(row: str, column: str) -> dict:
        return next(c for c in rows[row]["cells"] if c["column"] == column)

    alpha_beta = []
    for row in tables["table4"]["rows"]:
        for c in row["cells"]:
            if c["column"] in ("alpha", "beta"):
                alpha_beta.append({
                    "cell_id": c["cell_id"],
                    "row_index": c["row_index"],
                    "column_index": c["column_index"],
                    "line": c["line"],
                    "printed": c["printed"],
                    "stored": c["stored"],
                    "stored_value": c["stored_value"],
                    "unit": "daily regression coefficient (unitless)",
                })
    ddpg_sessions = []
    for session in history["sessions"]:
        if session["scheme"] != "once-trained":
            continue
        for record in session["agents"]:
            if record["agent"] == "ddpg":
                ddpg_sessions.append({
                    "session": session["id"],
                    "annual_return": record["annual_return"],
                    "sharpe": record["sharpe"],
                    "valid": "ddpg" in session["valid_agents"],
                    "cell": record["cell"],
                })
    return {
        "C60": {
            "claim": "v1 says the benchmark is the S&P 500; the code uses SPY",
            "get_baseline_spy_calls": refs["spy"]["get_baseline_spy_calls"],
            "spy_statistics": {k: refs["spy"][k] for k in
                               ("annual_return", "cumulative_return", "sharpe",
                                "max_drawdown")},
            "call_site": refs["spy"]["source"],
            "flag": ("supported: cell 52 calls get_baseline(ticker=\"SPY\") "
                     "twice and prints SPY's statistics"),
            "available_at": "references.spy and facts.C60",
        },
        "C61": {
            "claim": "alpha and beta are the intercept and slope of a regression of strategy returns on benchmark returns",
            "alpha_beta_cells": alpha_beta,
            "alpha_beta_cell_count": len(alpha_beta),
            "convention": "daily intercept; compounded as (1+alpha_d)^252-1 (v1/empyrical)",
            "available_at": "facts.C61.alpha_beta_cells; parent computes the C-61 arithmetic",
        },
        "C70": {
            "claim": "DDPG (retrained) max drawdown is -33.52%",
            "printed": cell("DDPG (retrained)", "max_drawdown")["printed"],
            "stored": cell("DDPG (retrained)", "max_drawdown")["stored"],
            "stored_percent": cell("DDPG (retrained)", "max_drawdown")["stored_value"],
            "scan_count": scan["found_count"],
            "scan_blobs": scan["found_blobs"],
            "classification": ("factual erratum in v1: the seven stored blobs "
                               "all hold -27.696%, not -33.52%"),
            "available_at": "facts.C70, tables.table4, ddpg_retrained_scan",
        },
        "C85": {
            **_c85(reader, history),
            "ddpg_once_trained_sessions": ddpg_sessions,
            "ddpg_retrained_annual_return": cell("DDPG (retrained)", "annual_return")["stored"],
            "ddpg_retrained_printed": cell("DDPG (retrained)", "annual_return")["printed"],
            "ddpg_get_model_kwargs": {
                s["id"]: (s.get("ddpg_kwargs") or {}).get("kwargs")
                for s in history["sessions"] if s["scheme"] == "once-trained"},
            "printed_kwargs_note": ("S4's printed DDPG kwargs are buffer 50000 and "
                                    "learning rate 0.001; section 5.5 records that "
                                    "the source says 100000 and 0.0005, and A0 "
                                    "reports the printed values."),
        },
        "TD3_drawdown_precision": {
            "cell_id": "table4/TD3/max_drawdown",
            "printed": cell("TD3", "max_drawdown")["printed"],
            "six_decimal_stored": cell("TD3", "max_drawdown")["stored"],
            "six_decimal_rounded": cell("TD3", "max_drawdown")["stored_rounded"],
            "three_decimal_copy": next(
                (c["stored"] for c in cell("TD3", "max_drawdown")["copies"]
                 if c["stored"] != cell("TD3", "max_drawdown")["stored"]), None),
            "classification": ("trace/precision mismatch only: the six-decimal "
                               "stream -0.252347 (-25.2347%) rounds to -25.23; "
                               "the stored tear sheet -25.235% rounds to v1's "
                               "-25.24%. No factual erratum."),
        },
    }


# ---------------------------------------------------------------------------
# Public API


def build_records(repo_root: str | Path = ".") -> dict:
    """Extract every registered record from the committed git objects.

    Returns a JSON-compatible dict; see the module docstring for its keys.
    Raises RecordError when an object is missing or an expected id differs.
    """
    inputs = load_inputs()
    cells = load_v1_cells()
    reader = Reader(repo_root, inputs)
    blobs = _blob_manifest(reader)
    table4 = _trace_table4(reader, cells)
    table3 = _trace_table3(reader, cells)
    scan = _scan_ddpg_retrained(reader)
    history = _history(reader)
    trials = _trial_counts(history)
    trials["variances"]["var2"] = _var2(repo_root)
    refs, state = _references(reader, history)
    checks = _checks({"table4": table4, "table3": table3}, scan,
                     history, trials, refs, state)
    facts = _facts({"table4": table4, "table3": table3}, history, scan,
                   refs, reader)
    return {
        "schema": SCHEMA,
        "registration": {
            "file": "reports/r7-wang-zhang-retest/preregistration.md",
            "sections": ["5.1", "5.2", "5.3", "7.6", "10.2"],
            "decisions": ["D10", "D11"],
        },
        "blobs": blobs,
        "tables": {"table4": table4, "table3": table3},
        "ddpg_retrained_scan": scan,
        "history": history,
        "trial_counts": trials,
        "references": refs,
        "state_vectors": state["state_vectors"],
        "checks": checks,
        "facts": facts,
    }


def write_history(records: dict, path: str | Path) -> None:
    Path(path).write_text(
        json.dumps(records, indent=2, sort_keys=False, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=".", help="repository root")
    parser.add_argument("--out", default="history.json", help="output path")
    args = parser.parse_args(argv)
    records = build_records(args.repo)
    write_history(records, args.out)
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
