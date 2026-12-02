#!/usr/bin/env python3
"""R7 A0 figures (post hoc), from the registered analyses only.

The four SVGs are the ones of ``preregistration.md`` section 10.2:

* ``ddpg_sessions.svg``: DDPG's four valid once-trained 2021 session results
  (S1, S2, S4, S6) against R0's per-seed distributions in setups A and B,
  with the excluded S5 artefact and v1's printed value drawn for transparency;
* ``seed_distributions.svg``: per-seed annual return and Sharpe for every
  agent and setup, with v1's printed value marked;
* ``seed_mean_equity.svg``: the equity of the seed-averaged daily returns in
  setup B (the registered headline setup) against 1/N, 2019-2020;
* ``cap_value.svg``: the D11 dollar values of the 100-share cap for AMZN,
  NVDA and the basket total at 2019-01-02 closes at 2021 price levels.

Every figure says "post hoc".  The module computes no statistic of its own:
seed statistics come from ``summary["A0.3"]`` (``seed_level_assembly``),
session records and the cap from ``history.json``, and the daily curves from
the pinned inputs.  ``svg.hashsalt`` is fixed and ``metadata={"Date": None}``
is passed to ``savefig``, so reruns are byte-identical (section 10.2).

Public API::

    render_figures(summary, history, printed, curves, dates, out)

``printed[agent]["annual_return"]`` is v1's printed rate as a fraction and
``printed[agent]["sharpe"]`` its annualised Sharpe ratio.  ``curves`` maps
``curves[setup][agent]`` to a ``(5, T)`` array of daily simple returns and
``curves[setup]["1/N"]`` to a ``(T,)`` array; ``dates[setup]`` holds the
``T + 1`` ISO date strings.  ``history`` is ``git_records.build_records()``'s
dict.  The CLI reads the standard post-run files and the pinned curves and
runs no analysis; ``printed`` is then taken from the registered claims in
``summary["A0.3"]``.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
AGENTS = ("a2c", "ppo", "ddpg", "td3", "sac")
SETUPS = {"A": "share rule", "B": "share rule off", "C": "benchmark task"}
METRICS = ("annual_return", "sharpe")
FIGURE_NAMES = (
    "ddpg_sessions.svg",
    "seed_distributions.svg",
    "seed_mean_equity.svg",
    "cap_value.svg",
)
HASHSALT = "r7-a0-figures"
POST_HOC = "post hoc \u2014 A0 reads committed records only; no training, backtest or download"
_COLORS = {
    "seed": "#4c72b0",
    "mean": "#1f4e79",
    "band": "#4c72b0",
    "v1": "#c44e52",
    "excluded": "#7f7f7f",
    "one_over_n": "#222222",
}
_AGENT_COLORS = {
    "a2c": "#4c72b0",
    "ppo": "#dd8452",
    "ddpg": "#55a868",
    "td3": "#c44e52",
    "sac": "#8172b3",
}
_SESSION_ORDER = {"S1": 0, "S2": 1, "S4": 2, "S5": 3, "S6": 4}


def _pyplot():
    """Import matplotlib lazily with the settings that make the SVGs stable."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    matplotlib.rcParams.update({
        "svg.hashsalt": HASHSALT,
        "svg.fonttype": "path",
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.titlesize": 10,
        "axes.labelsize": 9,
        "legend.fontsize": 8,
        "figure.max_open_warning": 0,
    })
    return plt


def _save(fig, plt, out, name):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    fig.supxlabel(POST_HOC, fontsize=7, color="0.35")
    fig.savefig(out / name, format="svg", metadata={"Date": None},
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _setups(summary):
    """``summary["A0.3"]`` as returned by ``stats_a0.seed_level_assembly``."""
    section = summary["A0.3"]
    return section.get("setups", section)


def _cell(summary, setup, agent, metric):
    return _setups(summary)[setup]["agents"][agent][metric]["stats"]


def _claimed(summary, printed, agent, metric):
    if printed is not None:
        value = (printed.get(agent) or {}).get(metric)
        if value is not None:
            return _annual_return(value) if metric == "annual_return" else float(value)
    return float(_cell(summary, "A", agent, metric)["claimed"])


def _annual_return(value):
    """A rate as a fraction; the 2021 notebooks print both fractions and ``%``."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        number = float(value)
    else:
        text = str(value).strip()
        if text.endswith("%"):
            return float(text[:-1]) / 100.0
        number = float(text)
    return number / 100.0 if abs(number) > 1.5 else number


def _sharpe(value):
    return float(str(value).strip().rstrip("%"))


def _value(metric, record):
    raw = record["annual_return" if metric == "annual_return" else "sharpe"]
    return _annual_return(raw) if metric == "annual_return" else _sharpe(raw)


def _session_records(history):
    rows = history["facts"]["C85"]["ddpg_once_trained_sessions"]
    return sorted(rows, key=lambda row: _SESSION_ORDER[row["session"]])


def _metric_label(metric):
    return "annual return" if metric == "annual_return" else "Sharpe ratio"


def _format_value(metric, value):
    return f"{value:.2%}" if metric == "annual_return" else f"{value:.2f}"


def _format_axis(metric, ax):
    if metric == "annual_return":
        ax.yaxis.set_major_formatter(lambda value, _: f"{value:.0%}")
    else:
        ax.yaxis.set_major_formatter(lambda value, _: f"{value:.2f}")


def _ddpg_sessions(summary, history, printed, out, plt):
    from matplotlib.patches import Rectangle

    rows = _session_records(history)
    lanes = [("R0 A\nseeds", None, "A"), ("R0 B\nseeds", None, "B")]
    lanes += [(row["session"], row, None) for row in rows]
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), constrained_layout=True)
    for ax, metric in zip(axes, METRICS):
        labels = []
        for position, (label, record, setup) in enumerate(lanes):
            labels.append(label)
            if record is None:
                stats = _cell(summary, setup, "ddpg", metric)
                values = np.asarray(stats["values"], dtype=float)
                low, high = stats["pi95"]
                ax.add_patch(Rectangle((position - 0.26, low), 0.52, high - low,
                                       facecolor=_COLORS["band"], alpha=0.16,
                                       edgecolor="none", zorder=1))
                ax.hlines(stats["mean"], position - 0.30, position + 0.30,
                          color=_COLORS["mean"], linewidth=1.4, zorder=3)
                offsets = np.linspace(-0.16, 0.16, values.size) if values.size > 1 else [0.0]
                ax.scatter(position + offsets, values, s=16, color=_COLORS["seed"],
                           alpha=0.85, zorder=4)
            else:
                value = _value(metric, record)
                valid = bool(record["valid"])
                ax.scatter([position], [value], marker="D", s=34,
                           facecolors=_COLORS["mean"] if valid else "white",
                           edgecolors=_COLORS["mean"] if valid else _COLORS["excluded"],
                           linewidths=1.3, zorder=5)
                ax.annotate(_format_value(metric, value), (position, value),
                            textcoords="offset points", xytext=(0, 8),
                            ha="center", fontsize=7,
                            color=_COLORS["mean"] if valid else _COLORS["excluded"])
        claimed = _claimed(summary, printed, "ddpg", metric)
        ax.axhline(claimed, color=_COLORS["v1"], linestyle="--", linewidth=1.1, zorder=2)
        ax.set_xticks(range(len(labels)))
        ax.set_xticklabels(labels, fontsize=8)
        ax.set_xlim(-0.55, len(lanes) - 0.45)
        ax.set_ylabel(_metric_label(metric))
        ax.set_title(_metric_label(metric).capitalize())
        _format_axis(metric, ax)
        ax.grid(axis="y", color="0.9", linewidth=0.6)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].legend(handles=[
        plt.Line2D([], [], marker="o", linestyle="", color=_COLORS["seed"],
                   label="R0 seed"),
        plt.Line2D([], [], color=_COLORS["mean"], linewidth=1.4, label="seed mean"),
        Rectangle((0, 0), 1, 1, facecolor=_COLORS["band"], alpha=0.16,
                  edgecolor="none", label="95% prediction interval"),
        plt.Line2D([], [], marker="D", linestyle="", color=_COLORS["mean"],
                   label="DDPG session (valid)"),
        plt.Line2D([], [], marker="D", linestyle="", markerfacecolor="white",
                   markeredgecolor=_COLORS["excluded"], color="none",
                   label="S5 (stale artefact, excluded)"),
        plt.Line2D([], [], color=_COLORS["v1"], linestyle="--",
                   label="v1 printed, Table 4"),
    ], loc="best")
    fig.suptitle("DDPG once-trained: 2021 sessions against R0's seed distributions", fontsize=11)
    _save(fig, plt, out, "ddpg_sessions.svg")


def _seed_distributions(summary, printed, out, plt):
    fig, axes = plt.subplots(len(SETUPS), len(METRICS), figsize=(12, 10.2),
                             constrained_layout=True)
    for row, (setup, setup_label) in enumerate(SETUPS.items()):
        for column, metric in enumerate(METRICS):
            ax = axes[row][column]
            for position, agent in enumerate(AGENTS):
                stats = _cell(summary, setup, agent, metric)
                values = np.asarray(stats["values"], dtype=float)
                offsets = (np.linspace(-0.14, 0.14, values.size)
                           if values.size > 1 else np.array([0.0]))
                ax.scatter(position + offsets, values, s=16, color=_COLORS["seed"],
                           alpha=0.85, zorder=3)
                low, high = stats["pi95"]
                ax.vlines(position, low, high, color=_COLORS["band"], linewidth=1.2,
                          zorder=2)
                ax.hlines(stats["mean"], position - 0.24, position + 0.24,
                          color=_COLORS["mean"], linewidth=1.4, zorder=3)
                claimed = _claimed(summary, printed, agent, metric)
                ax.scatter([position], [claimed], marker="D", s=30,
                           facecolors="white", edgecolors=_COLORS["v1"],
                           linewidths=1.2, zorder=4)
            ax.set_xticks(range(len(AGENTS)))
            ax.set_xticklabels([agent.upper() for agent in AGENTS])
            ax.set_title(f"{setup} \u2014 {setup_label}: {_metric_label(metric)}")
            ax.set_ylabel("annual return" if metric == "annual_return" else "annual Sharpe")
            _format_axis(metric, ax)
            ax.grid(axis="y", color="0.9", linewidth=0.6)
            ax.spines[["top", "right"]].set_visible(False)
    axes[0][0].legend(handles=[
        plt.Line2D([], [], marker="o", linestyle="", color=_COLORS["seed"],
                   label="R0 seed"),
        plt.Line2D([], [], color=_COLORS["mean"], linewidth=1.4,
                   label="seed mean"),
        plt.Line2D([], [], color=_COLORS["band"], linewidth=1.2,
                   label="95% prediction interval"),
        plt.Line2D([], [], marker="D", linestyle="", markerfacecolor="white",
                   markeredgecolor=_COLORS["v1"], label="v1 printed (Table 4)"),
    ], loc="best", ncol=2)
    fig.suptitle("Per-seed distributions against v1's printed values", fontsize=11)
    _save(fig, plt, out, "seed_distributions.svg")


def _equity(returns):
    returns = np.asarray(returns, dtype=float)
    return np.concatenate(([1.0], np.cumprod(1.0 + returns)))


def _seed_mean_equity(curves, dates, out, plt):
    setup = "B"
    daily = curves[setup]
    benchmark = np.asarray(daily["1/N"], dtype=float)
    count = benchmark.size
    if len(dates[setup]) != count + 1:
        raise ValueError(f"setup {setup}: expected {count + 1} dates, got {len(dates[setup])}")
    fig, ax = plt.subplots(figsize=(11, 5.2), constrained_layout=True)
    for agent in AGENTS:
        matrix = np.asarray(daily[agent], dtype=float)
        if matrix.ndim == 1:
            matrix = matrix[None, :]
        if matrix.shape[1] != count:
            raise ValueError(f"setup {setup}: {agent} has {matrix.shape[1]} returns, expected {count}")
        equity = _equity(matrix.mean(axis=0))
        ax.plot(np.arange(count + 1), equity, linewidth=1.4,
                color=_AGENT_COLORS[agent],
                label=f"{agent.upper()} (\u00d7{equity[-1]:.2f})")
    one_over_n = _equity(benchmark)
    ax.plot(np.arange(count + 1), one_over_n, linewidth=1.6, linestyle="--",
            color=_COLORS["one_over_n"], label=f"1/N (\u00d7{one_over_n[-1]:.2f})")
    start = dates[setup][0]
    end = dates[setup][-1]
    ticks = [0, count // 4, count // 2, 3 * count // 4, count]
    ax.set_xticks(ticks)
    ax.set_xticklabels([dates[setup][index][:7] for index in ticks])
    ax.set_xlim(0, count)
    ax.set_ylabel("growth of 1 (seed-averaged returns)")
    ax.set_title(f"Setup B ({SETUPS['B']}), seed-mean equity against 1/N, {start} to {end}")
    ax.grid(color="0.9", linewidth=0.6)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper left", ncol=2)
    _save(fig, plt, out, "seed_mean_equity.svg")


def _money(value):
    text = f"${float(value):,.2f}"
    return text[:-3] if text.endswith(".00") else text


def _cap_value(history, out, plt):
    cap = history["references"]["cap"]
    labels = ["AMZN\n100 shares", "NVDA\n100 shares", "Basket total\n100 shares each"]
    values = [float(cap["amzn_usd"]), float(cap["nvda_usd"]), float(cap["basket_usd"])]
    colors = [_AGENT_COLORS["ddpg"], _AGENT_COLORS["sac"], _COLORS["mean"]]
    fig, ax = plt.subplots(figsize=(8, 4.8), constrained_layout=True)
    bars = ax.bar(labels, values, width=0.55, color=colors)
    for bar, value in zip(bars, values):
        ax.annotate(_money(value), (bar.get_x() + bar.get_width() / 2, value),
                    textcoords="offset points", xytext=(0, 4),
                    ha="center", fontsize=9)
    ax.set_ylim(0, max(values) * 1.18)
    ax.yaxis.set_major_formatter(lambda value, _: f"${value:,.0f}")
    ax.set_ylabel("USD at 2021 price levels")
    ax.set_title("Value of the 100-share trade cap at 2019-01-02 closes")
    ax.text(0.5, 0.92, f"AMZN is {float(cap['amzn_share']):.1%} of the basket total",
            transform=ax.transAxes, ha="center", fontsize=8, color="0.35")
    ax.grid(axis="y", color="0.9", linewidth=0.6)
    ax.spines[["top", "right"]].set_visible(False)
    _save(fig, plt, out, "cap_value.svg")


def render_figures(summary, history, printed, curves, dates, out):
    """Draw the four registered SVGs into ``out`` and return their paths."""
    plt = _pyplot()
    out = Path(out)
    _ddpg_sessions(summary, history, printed, out, plt)
    _seed_distributions(summary, printed, out, plt)
    _seed_mean_equity(curves, dates, out, plt)
    _cap_value(history, out, plt)
    return tuple(out / name for name in FIGURE_NAMES)


def _read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _printed_from_summary(summary):
    cells = _setups(summary)["A"]["agents"]
    return {
        agent: {metric: float(cells[agent][metric]["stats"]["claimed"]) for metric in METRICS}
        for agent in AGENTS
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True,
                        help="figure directory, e.g. evidence/a0/figures")
    args = parser.parse_args(argv)
    out = args.out.resolve()
    source = out.parent if (out.parent / "summary.json").is_file() else HERE
    summary_path = source / "summary.json"
    history_path = source / "history.json"
    if not summary_path.is_file() or not history_path.is_file():
        parser.error(f"{source} holds no summary.json and history.json; run run_a0.py --out first")
    summary = _read_json(summary_path)
    history = _read_json(history_path)
    from run_a0 import load_curves

    # The shared loader re-checks the pinned curves against [S]; it runs no
    # A0 statistic.  Every plotted statistic was already written to summary.json.
    curves, dates, _ = load_curves(ROOT)
    paths = render_figures(summary, history, _printed_from_summary(summary),
                           curves, dates, out)
    print(f"Wrote {len(paths)} figures to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
