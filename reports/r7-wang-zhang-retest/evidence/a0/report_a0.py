"""Readings and paper-facing tables from the registered A0 analyses."""

from __future__ import annotations

from itertools import product
import math

from stats_a0 import (
    alpha_compounded_from_linear as _compounded_alpha,
    alpha_linear_from_compounded as _linear_alpha,
    break_even_label,
    break_even_trials,
    comparative_assembly,
    deflated_sharpe_from_moments,
    level_reading,
    psr_from_moments,
    sample_moments,
    seed_level_assembly,
    t_ppf,
)

AGENTS = ("a2c", "ppo", "ddpg", "td3", "sac")
SETUPS = {"A": "share-rule", "B": "share-no-rule", "C": "benchmark"}
T = 504
SQRT_PPY = math.sqrt(252)
GRID = (1, 2, 3, 4, 5, 7, 10, 15, 21, 30, 46, 50, 100)


def _value(value, unit):
    return value / 100 if unit == "percent" else value


def v1_tables(source):
    """The Table 4 rows, with percentages expressed as decimal returns."""
    return {
        row["row"].lower(): {c["column"]: _value(c["value"], c["unit"]) for c in row["cells"]}
        for row in source["table4"]["rows"]
    }


def _annual_mean(annual_return, sharpe):
    """Smaller root of the registered C-61 quadratic, without cancellation."""
    q = 1 / (2 * sharpe**2) + 1 / T
    log_growth = math.log1p(annual_return)
    return 2 * log_growth / (1 + math.sqrt(1 - 4 * q * log_growth))


def alpha_analysis(printed, r0, spy):
    rows, intersections = {}, {}
    for agent, row in printed.items():
        annual, sr, alpha, beta = (row[key] for key in ("annual_return", "sharpe", "alpha", "beta"))
        rows[agent] = {"compounded": alpha, "linear": _linear_alpha(alpha),
                       "linear_rounding_interval": [_linear_alpha(alpha - .005), _linear_alpha(alpha + .005)],
                       "beta": beta, "benchmark": "SPY"}
        corners = product((annual - .00005, annual + .00005), (sr - .005, sr + .005),
                          (alpha - .005, alpha + .005), (beta - .005, beta + .005))
        points = [((_annual_mean(g, s) - a) / b, (_annual_mean(g, s) - _linear_alpha(a)) / b)
                  for g, s, a, b in corners]
        for convention, values in zip(("linear", "compounded"), zip(*points)):
            rows[agent][f"benchmark_mean_{convention}_interval"] = [min(values), max(values)]
    for convention in ("linear", "compounded"):
        bounds = [row[f"benchmark_mean_{convention}_interval"] for row in rows.values()]
        low, high = max(lo for lo, _ in bounds), min(hi for _, hi in bounds)
        intersections[convention] = [low, high] if low <= high else None
    return {"v1": rows, "r0": {
        setup: {agent: {"linear": row["alpha"], "compounded": _compounded_alpha(row["alpha"]), "benchmark": "1/N"}
                for agent, row in (r0["per_setup"][key] | ({"lstm": r0["lstm"]} if setup == "C" else {})).items()}
        for setup, key in SETUPS.items()},
        "c61": {"benchmark_mean_intersection": intersections,
                "benchmark_mean_spy": _annual_mean(float(spy["annual_return"]), float(spy["sharpe"])),
                "reading": "compounded, against SPY, rf 0" if (
                    intersections["compounded"] is not None and intersections["linear"] is None
                ) else "not established"}}


def dsr_analysis(history, curves):
    trials = history["trial_counts"]
    var = trials["variances"]
    stored = history["history"]["six_decimal_session_copy"]["agents"]
    output = {}
    for agent in AGENTS:
        sr_annual = float(stored[agent]["sharpe"])
        sr = sr_annual / SQRT_PPY
        moments = sample_moments(curves["B"][agent].mean(axis=0))
        n_agent = trials["per_agent_valid_once_trained"][agent]
        counts = sorted({*GRID, n_agent, trials["once_trained_total"], trials["scored_total"]})
        variances = {"Var-1": var["var1"],
                     "Var-2": var["var2"]["per_agent"][agent]["per_period_variance"],
                     "Var-3": var["var3"][agent]["per_period_variance"],
                     "Var-4": var["var4"]["per_period_variance"]}

        def grid(variance, skew, kurt):
            return {
                "variance": variance,
                "grid": {str(n): deflated_sharpe_from_moments(sr, T, skew, kurt, n, variance) for n in counts},
                "break_even": break_even_label(break_even_trials(sr, T, skew, kurt, variance)),
                "psr_1n": psr_from_moments(sr, T, skew, kurt, 1.1049 / SQRT_PPY),
                "psr_spy": psr_from_moments(sr, T, skew, kurt, .997196 / SQRT_PPY),
            }

        output[agent] = {"stored_sharpe": sr_annual, "agent_trial_count": n_agent, "moments": {
            name: {"skew": skew, "non_excess_kurtosis": kurt,
                   "floored": {k: grid(max(v, 1 / T), skew, kurt) for k, v in variances.items()},
                   "unfloored": {k: grid(v, skew, kurt) for k, v in variances.items() if k != "Var-1"}}
            for name, skew, kurt in (("normal", 0, 3), ("R0_B", moments["skew"], moments["kurtosis"]))}}
    return {"benchmark": "zero-skill trial maximum, not 1/N", "trial_counts_exclude_seeds": True, "agents": output}


def _limits(market, seeds, printed):
    low_power = all(row["mde80"] > row["implied_edge"] for group in market["power"]["by_cell"].values()
                    for row in group.values() if row["implied_edge"] > 0)
    noise = {}
    for setup, group in seeds["setups"].items():
        noise[setup] = {}
        for agent, cells in group["agents"].items():
            delta = round(printed[f"{agent} (retrained)"]["annual_return"] - printed[agent]["annual_return"], 4)
            half = t_ppf(.975, 4) * cells["annual_return"]["stats"]["sd"] * math.sqrt(2)
            noise[setup][agent] = {"delta": delta, "half_width": half, "within_seed_noise": abs(delta) <= half}
    return {
        "C-93": {"reading": "supported" if low_power else "partly", "generalisation": "untested"},
        "C-94": {"reading": "supported" if sum(x["within_seed_noise"] for x in noise["B"].values()) >= 3 else "partly",
                 "setups": noise, "note": "R0 differs from v1; its seed noise is not a test of the retraining effect."},
    }


def _claim_readings(summary, history, printed):
    results = []
    v1 = "https://arxiv.org/src/2609.31870v1"

    def add(claim, line, quote, metric, claimed, ours, reading, rule, *, cell=None, setup=None, level="L2"):
        stats = cell["stats"] if cell else {}
        results.append({
            "id": claim, "quote": quote, "source": {"url": v1, "line": line}, "metric": metric,
            "claimed": claimed, "ours": ours, "ci95": stats.get("ci95"), "level": level,
            "reading": reading, "status": "post hoc", "rule": rule, "setup": setup,
            "lab_rule_symbol": stats.get("lab_rule", {}).get("symbol"), "pi": stats.get("pi95"),
            "rank": stats.get("rank"), "half_width": stats.get("pi_half_width"),
        })

    rows = {row["row"].lower(): row for row in history["tables"]["table4"]["rows"]}
    row_ids = dict(zip(AGENTS, ("C-65", "C-67", "C-69", "C-71", "C-73")))
    for setup, group in summary["A0.3"]["setups"].items():
        for agent, cells in group["agents"].items():
            row = rows[agent]
            quote = " & ".join([row["row"], *(c["printed"] for c in row["cells"])])
            for metric, cell in cells.items():
                add(row_ids[agent], row["line"], quote, metric, printed[agent][metric], cell["stats"]["mean"],
                    cell["label"], "§8.1", setup=setup, cell=cell)
        for claim, line, path, metrics, quote in (
            ("C-05", 63, "ddpg_highest", ("annual_return", "sharpe"),
             r"DDPG achieves the highest annual return (55.5\%), Sharpe ratio (1.38), and alpha (0.22)"),
            ("C-81", 340, "ddpg_highest", ("annual_return", "sharpe"),
             r"DDPG attains the highest annual return (55.51\%), cumulative return (142.26\%), Sharpe ratio (1.38), and alpha (0.22)"),
            ("C-89", 350, "ddpg_highest", ("annual_return",),
             r"On the 2019--2020 test period, the DRL agents achieved the highest returns, led by DDPG with a 55.51\% annual return"),
            ("C-07", 63, "better_balance", ("max_drawdown",),
             r"TD3 and SAC offer a better risk--return balance, with Sharpe ratios of 1.37 and 1.33 and maximum drawdowns of about 25\%."),
            ("C-83", 340, "better_balance", ("max_drawdown",),
             r"TD3 and SAC offer a better balance between return and risk, with Sharpe ratios of 1.37 and 1.33 and maximum drawdowns of $-25.24\%$ and $-24.19\%$, respectively."),
        ):
            for metric in metrics:
                comparison = summary["A0.9"][setup][path][metric]
                add(claim, line, quote, metric, "ordering", comparison, comparison["symbol"], "§8.2", setup=setup)
    facts = history["facts"]
    for claim, line, quote, metric, claimed, ours, reading in (
        ("C-51", 267, "where $k$ is the maximum number of shares per trade",
         "cap", None, summary["A0.7"]["cap"], "100 shares"),
        ("C-60", 304, r"with the S\&P~500 index as the benchmark",
         "benchmark", "S&P 500", facts["C60"],
         "benchmark was SPY" if facts["C60"]["get_baseline_spy_calls"] else "not established"),
        ("C-61", 304, "alpha and beta are the intercept and slope of a regression of strategy returns on benchmark returns",
         "alpha convention", "intercept", summary["A0.8"]["c61"], summary["A0.8"]["c61"]["reading"]),
        ("C-70", 325, r"DDPG (retrained) & 29.82\% & 68.72\% & 1.09 & $-33.52\%$ & 0.04 & 1.02",
         "max_drawdown", -.3352, facts["C70"],
         "erratum confirmed" if history["ddpg_retrained_scan"]["matches_expected"] else "not confirmed"),
        ("C-85", 342, "In our experience, DDPG is difficult to tune to a suitable configuration for every retraining window",
         "configuration", "window-specific tuning", facts["C85"],
         "withdrawn as worded" if facts["C85"]["supported"] else "not established"),
    ):
        add(claim, line, quote, metric, claimed, ours, reading, "§8.3", level="record")
    for claim, metric, quote in (
        ("C-93", "power", "The test period covers only two years (2019--2020), which include both a strong bull market and the COVID-19 crash of early 2020, so the results may not generalize to other market regimes."),
        ("C-94", "seed dispersion", "Finally, DRL performance is known to be sensitive to random seeds and hyperparameters, and we do not report variability across runs."),
    ):
        result = summary["limitations"][claim]
        add(claim, 352, quote, metric, None, result, result["reading"], "§8.4")
    return results


def collate(r0, history, printed, curves, market):
    p = market["primary"]["seed_0"]["holm"]["p_adjusted"]
    resolved = market["primary"]["stability"]["resolved_reject"]
    edge = {s: {a: p[f"{s}.{a}"] if resolved[f"{s}.{a}"] else None for a in AGENTS} for s in SETUPS}
    seed_edge = {s: {a: row["edge"] for a, row in group.items()}
                 for s, group in market["secondary"]["seed_mean"].items()}
    seeds = seed_level_assembly(r0["per_setup"], printed, edge_holm=edge, seed_mean_above=seed_edge)
    for setup, group in seeds["setups"].items():
        for row in history["tables"]["table4"]["rows"]:
            agent = row["row"].lower()
            if agent not in AGENTS:
                continue
            for orig in row["cells"]:
                metric = orig["column"]
                if metric not in group["agents"][agent]:
                    continue
                cell = group["agents"][agent][metric]
                r0_row = r0["per_setup"][SETUPS[setup]][agent]
                options = {"metric": metric, "edge_holm": edge[setup][agent],
                           "seed_mean_interval_above": seed_edge[setup][agent], "r0_p": r0_row["p_value"]}
                alt = level_reading(r0_row[metric]["values"], _value(orig["stored_value"], orig["unit"]), **options)
                cell["stored_value_reading"] = {"claimed": alt["stats"]["claimed"], "label": alt["label"],
                                                "agrees": alt["symbol"] == cell["symbol"] and alt["reading"] == cell["reading"]}
                if metric == "annual_return" and setup in {"A", "B"}:
                    value = math.expm1(math.log1p(printed[agent]["cumulative_return"]) / 2)
                    normalised = level_reading(r0_row[metric]["values"], value, **options)
                    cell["common_exponent"] = {"value": value, "label": normalised["label"]}
    summary = {"schema": "r7-a0-summary/1", "status": "post hoc",
               "A0.1": {"tables": {name: {k: table[k] for k in ("match_count", "total", "mismatches")}
                                   for name, table in history["tables"].items()},
                        "ddpg_retrained_scan": history["ddpg_retrained_scan"]},
               "A0.2": history["checks"],
               "A0.3": seeds,
               "A0.4": {k: v for k, v in market.items() if k not in {"power", "mintrl"}},
               "A0.5": {"power": market["power"], "mintrl": market["mintrl"]},
               "A0.6": dsr_analysis(history, curves),
               "A0.7": history["references"],
               "A0.8": alpha_analysis(printed, r0, history["references"]["spy"]),
               "A0.9": comparative_assembly(r0["per_setup"]),
               "limitations": _limits(market, seeds, printed)}
    return summary, _claim_readings(summary, history, printed)


def _fmt(value):
    return "—" if value is None else f"{value:.6g}" if isinstance(value, float) else str(value)


def write_tables(summary, path):
    """Emit stable labels and JSON pointers for the numbers v2 cites."""
    sections = ["# R7 A0 — post hoc readings of committed records", "",
                "No training, backtest or data download. See `summary.json` for the complete outputs.", ""]

    def table(title, columns, rows):
        sections.extend((f"## {title}", "", "| " + " | ".join(columns) + " |",
                         "|" + "---|" * len(columns)))
        sections.extend("| " + " | ".join(_fmt(x) for x in row) + " |" for row in rows)
        sections.append("")

    trace = summary["A0.1"]["tables"]
    table("T1 — v1 cell trace", ("v1 table", "Matches", "Total", "JSON key"),
          ((key, row["match_count"], row["total"], f"`A0.1.tables.{key}`") for key, row in trace.items()))
    market = summary["A0.4"]
    primary = market["primary"]["seed_0"]
    stability = market["primary"]["stability"]
    table("T6 — family F-1N (ensemble estimand)",
          ("Setup", "Agent", "Δ Sharpe", "Primary p", "Holm p", "Block", "Full blocks", "JSON key"),
          ((s, a, row["delta"], row["p"], primary["holm"]["p_adjusted"][f"{s}.{a}"], row["block"],
            f"{row['l']} (few blocks)" if row["l"] < 20 else row["l"], f"`A0.4.primary.seed_0.cells.{s}.{a}`")
           for s, group in primary["cells"].items() for a, row in group.items()))
    sections.extend((f"Bootstrap stability: {stability['unresolved_cells'] or 'no cell crossed 0.05'}.", ""))
    table("T7 — precision and power", ("Setup", "Agent", "SE", "MDE80", "MDE80, Holm", "Implied edge",
                                       "Power", "Power, Holm", "JSON key"),
          ((s, a, row["se_primary_annual"], row["mde80"], row["mde80_holm_first_bar"], row["implied_edge"],
            row["power_against_v1_edge"], row["power_holm_first_bar"], f"`A0.5.power.by_cell.{s}.{a}`")
           for s, group in summary["A0.5"]["power"]["by_cell"].items() for a, row in group.items()))
    table("T9 — 2021 reference points", ("Reference", "Annual return", "Cumulative return", "Sharpe", "MDD", "JSON key"),
          ((key, *(row.get(metric) for metric in ("annual_return", "cumulative_return", "sharpe", "max_drawdown")),
            f"`A0.7.{key}`") for key, row in summary["A0.7"].items() if key != "cap"))
    table("T10 — deflated Sharpe (normal moments, variance floor)",
          ("Agent", "Stored Sharpe", "N=4", "N=21", "N=46", "Break-even N", "PSR vs 1/N", "JSON key"),
          ((a, row["stored_sharpe"], grid["grid"]["4"], grid["grid"]["21"], grid["grid"]["46"],
            grid["break_even"], grid["psr_1n"], f"`A0.6.agents.{a}.moments.normal.floored.Var-1`")
           for a, row in summary["A0.6"]["agents"].items() for grid in [row["moments"]["normal"]["floored"]["Var-1"]]))
    path.write_text("\n".join(sections), encoding="utf-8")
