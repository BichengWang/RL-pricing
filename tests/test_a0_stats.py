"""Registered checks of A0's statistics module (post hoc).

Only committed R0 records, v1_cells.json and synthetic arrays are read; no A0
output is computed or pinned.  The checks are the ones registered in
``reports/r7-wang-zhang-retest/preregistration.md`` section 10.3 that belong
to this module, plus the known-item reproductions of sections 7.1, 7.3, 7.4,
7.5 and 8 and the A0.3/A0.9 assemblies.  The section 7.2 market checks live in
``tests/test_a0_market.py``.
"""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
A0 = ROOT / "reports/r7-wang-zhang-retest/evidence/a0"
R0 = ROOT / "reports/r0-wang-zhang-2026/evidence"

_SPEC = importlib.util.spec_from_file_location("stats_a0", A0 / "stats_a0.py")
stats = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(stats)

AGENTS = ("a2c", "ppo", "ddpg", "td3", "sac")
SETUP_KEYS = {"A": "share-rule", "B": "share-no-rule", "C": "benchmark"}
V1 = {
    "a2c": {"annual_return": 0.2047, "sharpe": 0.82, "max_drawdown": -0.3111},
    "ppo": {"annual_return": 0.2789, "sharpe": 1.09, "max_drawdown": -0.2533},
    "ddpg": {"annual_return": 0.5551, "sharpe": 1.38, "max_drawdown": -0.3352},
    "td3": {"annual_return": 0.4200, "sharpe": 1.37, "max_drawdown": -0.2524},
    "sac": {"annual_return": 0.3895, "sharpe": 1.33, "max_drawdown": -0.2419},
}


def _summary():
    return json.loads((R0 / "summary.json").read_text())


def _values(setup, agent, metric):
    return _summary()["per_setup"][SETUP_KEYS[setup]][agent][metric]["values"]


# --------------------------------------------------------------------------
# Distribution functions and Holm
# --------------------------------------------------------------------------


def test_t_quantiles_and_welch_df_cdf():
    assert stats.t_ppf(0.975, 4) == pytest.approx(2.7764451052, abs=1e-9)
    assert stats.t_ppf(0.975, 3) == pytest.approx(3.1824463053, abs=1e-9)

    x = np.array([0.05, 0.02, 0.08, 0.01, 0.04])
    y = np.array([0.01, -0.02, 0.03, 0.00, 0.02])
    result = stats.welch_t(x, y)
    assert result["df"] == pytest.approx(7.1741492708, abs=1e-9)
    p = stats.t_sf(result["t"], result["df"])
    try:
        from scipy import stats as scipy_stats
    except ImportError:
        assert p == pytest.approx(0.034442319971262986, rel=1e-12)
    else:
        assert p == pytest.approx(float(scipy_stats.t.sf(result["t"], result["df"])), rel=1e-12)
        assert stats.t_cdf(result["t"], result["df"]) == pytest.approx(
            float(scipy_stats.t.cdf(result["t"], result["df"])), rel=1e-12
        )


def test_pi_multiplier_at_five_and_four_seeds():
    assert stats.pi_multiplier(5) == pytest.approx(3.0414, abs=5e-5)
    assert stats.pi_multiplier(4) == pytest.approx(3.5581, abs=5e-5)


def test_holm_known_vector_and_mapping():
    adjusted = stats.holm([0.01, 0.04, 0.03, 0.005])
    assert adjusted == pytest.approx([0.03, 0.06, 0.06, 0.02], abs=1e-15)
    mapped = stats.holm({"a": 0.01, "b": 0.04, "c": 0.03, "d": 0.005})
    assert mapped == pytest.approx({"a": 0.03, "b": 0.06, "c": 0.06, "d": 0.02}, abs=1e-15)


# --------------------------------------------------------------------------
# Section 7.1 known readings
# --------------------------------------------------------------------------


def test_seed_stats_reproduce_level_readings_and_predictive_p():
    # K3 and K19: DDPG annual return in B is inside [5.258%, 55.974%] with p 0.0263.
    values = _values("B", "ddpg", "annual_return")
    result = stats.seed_stats(values, claimed=0.5551, metric="annual_return")
    assert result["reading"] == "inside"
    assert result["pi95"] == pytest.approx([0.05258, 0.55974], abs=1e-5)
    assert result["predictive_p_upper"] == pytest.approx(0.0263, abs=5e-5)
    assert result["rank"]["p"] == pytest.approx(1 / 6)
    assert result["lab_rule"]["symbol"] == "\u2717"

    # K3/K19: DDPG annual return in A is above the PI (p 0.0043).
    result_a = stats.seed_stats(_values("A", "ddpg", "annual_return"), claimed=0.5551, metric="annual_return")
    assert result_a["reading"] == "above"
    assert result_a["predictive_p_upper"] == pytest.approx(0.0043, abs=5e-5)


def test_lab_rule_k5_and_leave_one_out_k6():
    summary = _summary()["per_setup"]

    def symbol(setup, agent, metric):
        key = SETUP_KEYS[setup]
        return stats.lab_rule_symbol(
            V1[agent][metric],
            stats.r0_seed_stats(summary[key][agent][metric]["values"]),
            p=summary[key][agent]["p_value"],
        )

    assert symbol("A", "ddpg", "annual_return") == "\u2717"
    assert symbol("B", "ddpg", "sharpe") == "\u2717"
    assert symbol("A", "ddpg", "sharpe") == "\u25d0"
    assert symbol("C", "a2c", "sharpe") == "\u25d0"

    # K6: dropping seed 0 turns DDPG, TD3 and SAC Sharpe in A into x;
    # in B dropping seed 0 turns TD3 into x and dropping seed 4 turns PPO into x.
    for setup, agent, dropped in (("A", "ddpg", 0), ("A", "td3", 0), ("A", "sac", 0), ("B", "td3", 0), ("B", "ppo", 4)):
        key = SETUP_KEYS[setup]
        leave_out = stats.leave_one_out_lab(
            summary[key][agent]["sharpe"]["values"], V1[agent]["sharpe"], p=summary[key][agent]["p_value"]
        )
        assert leave_out[dropped]["symbol"] == "\u2717"


def test_friedman_reproduces_r0_sharpe_p():
    summary = _summary()["per_setup"]
    matrix = np.array([summary["share-rule"][agent]["sharpe"]["values"] for agent in AGENTS])
    result = stats.friedman(matrix)
    assert result["chi2"] == pytest.approx(11.68, abs=0.01)
    assert result["p"] == pytest.approx(0.019896, abs=5e-7)
    assert result["ties"] is False


def test_v1_levels_and_seed_level_assembly():
    cells = json.loads((A0 / "v1_cells.json").read_text())
    levels = stats.v1_levels_from_cells(cells)
    assert levels["ddpg"]["annual_return"] == pytest.approx(0.5551)
    assert levels["ddpg"]["max_drawdown"] == pytest.approx(-0.3352)
    assert levels["sac"]["sharpe"] == pytest.approx(1.33)

    assembled = stats.seed_level_assembly(_summary()["per_setup"], levels)
    assert assembled["family_size"] == 15
    assert set(assembled["setups"]) == {"A", "B", "C"}
    b_ddpg = assembled["setups"]["B"]["agents"]["ddpg"]["annual_return"]
    assert b_ddpg["reading"] == "inside"
    assert b_ddpg["stats"]["predictive_p_upper"] == pytest.approx(0.0263, abs=5e-5)
    # Section 8.1: inside the PI, so the level symbol is the partial reading;
    # the lab rule prints x beside it because no seed reaches 55.51%.
    assert b_ddpg["symbol"] == "\u25d0"
    assert b_ddpg["stats"]["lab_rule"]["symbol"] == "\u2717"
    # K19: Holm over A's 15 cells leaves none below 0.05, the smallest being 0.0597.
    a_ddpg = assembled["setups"]["A"]["agents"]["ddpg"]["annual_return"]
    assert a_ddpg["symbol"] == "\u2717"
    assert a_ddpg["above_after_holm"] is False
    assert a_ddpg["predictive_p_holm"] == pytest.approx(0.0597, abs=5e-5)
    assert assembled["setups"]["A"]["friedman"]["sharpe"]["p"] == pytest.approx(0.019896, abs=5e-7)
    assert len(assembled["setups"]["A"]["holm_predictive"]["cells"]) == 15
    json.dumps(assembled)


# --------------------------------------------------------------------------
# Section 7.3 and 7.4: MinTRL, PSR, DSR
# --------------------------------------------------------------------------


def test_psr_at_min_trl_is_095():
    for sr, star, skew, kurt in (
        (1.38 / math.sqrt(252), 0.0, 0.0, 3.0),
        (0.82 / math.sqrt(252), 0.0, 0.0, 3.0),
        (0.15, 0.05, -0.4, 5.0),
    ):
        length = stats.min_track_record(sr, star, skew=skew, kurt=kurt)
        assert length["defined"] is True
        assert stats.psr_from_moments(sr, length["sessions"], skew, kurt, star) == pytest.approx(0.95, abs=1e-12)
    assert stats.min_track_record(0.05, 0.05)["sessions"] is None


def test_dsr_from_moments_equals_scoring_deflated_sharpe():
    from rl.bench import scoring

    rng = np.random.default_rng(7)
    returns = rng.standard_t(5, 600) * 0.01 + 0.0004
    moments = stats.sample_moments(returns)
    for trials, variance in ((1, 1 / 600), (5, 1 / 600), (10, 2 / 600), (21, 0.03)):
        ours = stats.deflated_sharpe_from_moments(
            moments["sharpe"], moments["n"], moments["skew"], moments["kurtosis"], trials, variance
        )
        theirs = scoring.deflated_sharpe(returns, trials, variance)
        assert ours == pytest.approx(theirs, abs=1e-12)


def test_sharpe_variance_floor_and_break_even():
    assert stats.sharpe_variance_floor(0.001, 504) == pytest.approx(1 / 504)
    assert stats.sharpe_variance_floor(0.01, 504) == pytest.approx(0.01)
    # With a negative Sharpe, the DSR is already below 0.95 at N = 1.
    assert stats.break_even_trials(-0.05, 504, 0.0, 3.0, 1 / 504) == 1
    assert stats.break_even_label(None) == ">1,000"


# --------------------------------------------------------------------------
# Section 7.5: alpha conversions and K13
# --------------------------------------------------------------------------


def test_alpha_conversions_reproduce_k13_and_round_trip():
    # K13: R0 SAC B linear 7.54% is 7.83% compounded.
    assert stats.alpha_compounded_from_linear(0.0754021862438531) == pytest.approx(0.0783, abs=5e-5)
    # K13: v1's compounded cells read linearly as 0.199, 0.166, 0.140, 0.182, -0.030.
    for compounded, linear in ((0.22, 0.199), (0.18, 0.166), (0.15, 0.140), (0.20, 0.182), (-0.03, -0.030)):
        assert stats.alpha_linear_from_compounded(compounded) == pytest.approx(linear, abs=5e-4)

    for daily in (-0.0005, 0.0, 0.0003):
        assert stats.alpha_daily_from_compounded(stats.alpha_compounded(daily)) == pytest.approx(daily, abs=1e-15)
        assert stats.alpha_daily_from_linear(stats.alpha_linear(daily)) == pytest.approx(daily, abs=1e-18)
    lo, hi = stats.alpha_convert_interval(0.22, 0.005, from_convention="compounded", to_convention="linear")
    assert lo < stats.alpha_linear_from_compounded(0.22) < hi


def test_common_exponent_reading_reproduces_k26():
    # K26: DDPG's stored cumulative 1.422632 gives 55.648% at 252/504.
    assert stats.annual_return_at_exponent(1.422632, 252 / 504) == pytest.approx(0.55648, abs=5e-5)
    reading = stats.common_exponent_reading(_values("B", "ddpg", "annual_return"), 1.422632)
    assert reading["claimed"] == pytest.approx(0.55648, abs=5e-5)
    assert reading["reading"] == "inside"


# --------------------------------------------------------------------------
# Section 7.7 and 8.2: K21 comparative readings
# --------------------------------------------------------------------------


def test_comparative_readings_reproduce_k21():
    summary = _summary()["per_setup"]

    def values(setup, agent, metric):
        return np.asarray(summary[SETUP_KEYS[setup]][agent][metric]["values"], dtype=float)

    # "DDPG highest" Sharpe in C is x: A2C against DDPG, t -4.30, df 4.0,
    # Holm-adjusted two-sided p 0.0492.
    family = {agent: (values("C", "ddpg", "sharpe"), values("C", agent, "sharpe")) for agent in ("a2c", "ppo", "td3", "sac")}
    result = stats.comparative_claim(family)
    assert result["symbol"] == "\u2717"
    a2c = result["comparisons"]["a2c"]
    assert a2c["t"] == pytest.approx(-4.30, abs=0.01)
    assert a2c["df"] == pytest.approx(4.0, abs=0.05)
    assert a2c["p_two_sided_holm"] == pytest.approx(0.0492, abs=5e-5)

    # "DDPG highest" annual return in C is ?; A2C and PPO reverse on the mean
    # with Holm-adjusted two-sided p 0.0808 and 0.0931.
    family = {
        agent: (values("C", "ddpg", "annual_return"), values("C", agent, "annual_return"))
        for agent in ("a2c", "ppo", "td3", "sac")
    }
    result = stats.comparative_claim(family)
    assert result["symbol"] == "?"
    assert result["comparisons"]["a2c"]["p_two_sided_holm"] == pytest.approx(0.0808, abs=5e-5)
    assert result["comparisons"]["ppo"]["p_two_sided_holm"] == pytest.approx(0.0931, abs=5e-5)

    # "TD3 and SAC better balance" is ? in every setup; per agent A TD3 ?, SAC
    # circle, B TD3 ?, SAC circle, C TD3 circle, SAC ?.
    expected = {
        "A": ("?", "?", "\u25d0"),
        "B": ("?", "?", "\u25d0"),
        "C": ("?", "\u25d0", "?"),
    }
    for setup, (joint, td3_symbol, sac_symbol) in expected.items():
        family = {
            agent: (
                stats.orient("max_drawdown", values(setup, agent, "max_drawdown")),
                stats.orient("max_drawdown", values(setup, "ddpg", "max_drawdown")),
            )
            for agent in ("td3", "sac")
        }
        result = stats.comparative_claim(family)
        assert result["symbol"] == joint
        assert result["comparisons"]["td3"]["symbol"] == td3_symbol
        assert result["comparisons"]["sac"]["symbol"] == sac_symbol

    assembled = stats.comparative_assembly(summary)
    assert assembled["C"]["ddpg_highest"]["sharpe"]["symbol"] == "\u2717"
    assert assembled["A"]["ddpg_highest"]["annual_return"]["symbol"] == "?"
    assert assembled["A"]["better_balance"]["max_drawdown"]["symbol"] == "?"
    assert assembled["C"]["better_balance"]["max_drawdown"]["comparisons"]["td3"]["symbol"] == "\u25d0"
    assert assembled["C"]["better_balance"]["max_drawdown"]["comparisons"]["sac"]["symbol"] == "?"
    assert "paired" in assembled["A"]["ddpg_highest"]
    assert "descriptive" in assembled["A"]["better_balance"]
    json.dumps(assembled)
