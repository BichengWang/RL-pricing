"""A0 §7.2/§7.3 market-noise orchestration: synthetic inputs, known components."""

import json
import math
import os
import sys
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
A0 = ROOT / "reports/r7-wang-zhang-retest/evidence/a0"
if str(A0) not in sys.path:
    sys.path.insert(0, str(A0))

import market_a0  # noqa: E402

AGENTS = ("a2c", "ppo", "ddpg", "td3", "sac")
SETUPS = ("A", "B", "C")


def synthetic_curves(*, T=64, n_seeds=5, seed=7):
    rng = np.random.default_rng(seed)
    curves = {}
    for j, setup in enumerate(SETUPS):
        benchmark = rng.normal(0.0005, 0.010, T)
        block = {"1/N": benchmark}
        for agent in AGENTS:
            block[agent] = np.array(
                [0.55 * benchmark + rng.normal(0.0002, 0.007, T) for _ in range(n_seeds)]
            )
        if setup == "C":
            block["lstm"] = np.array(
                [0.45 * benchmark + rng.normal(0.0001, 0.009, T) for _ in range(n_seeds)]
            )
        curves[setup] = block
    return curves


@pytest.fixture(scope="module")
def analysis(tmp_path_factory):
    primary = tmp_path_factory.mktemp("a0-market") / "primary.json"
    curves = synthetic_curves()
    result = market_a0.time_analysis(
        curves, boot=40, seeds=(0, 1), primary_path=primary
    )
    return result, primary


def test_primary_payload_is_on_disk_before_secondary(monkeypatch, tmp_path):
    primary = tmp_path / "primary.json"
    real = market_a0.r0_bootstrap
    called = {"secondary": False}

    def spy(*args, **kwargs):
        called["secondary"] = True
        assert primary.exists()
        payload = json.loads(primary.read_text())
        assert set(payload) >= {"seed_0", "seed_1", "family", "stability"}
        assert payload["family"]["n_tests"] == 15
        assert payload["seed_0"]["holm"]["p_adjusted"]
        assert "secondary" not in payload
        return real(*args, **kwargs)

    monkeypatch.setattr(market_a0, "r0_bootstrap", spy)
    result = market_a0.time_analysis(
        synthetic_curves(T=64, n_seeds=2),
        boot=10,
        seeds=(0, 1),
        primary_path=primary,
    )
    assert called["secondary"]
    assert result["primary"] == json.loads(primary.read_text())


def test_family_schema_excludes_lstm_but_tests_it(analysis):
    result, _ = analysis
    family = result["primary"]["family"]
    assert family["name"] == "F-1N"
    assert family["n_tests"] == 15
    assert family["excluded"] == ["lstm"]
    assert len(family["cells"]) == 15
    for seed in (0, 1):
        block = result["primary"][f"seed_{seed}"]
        assert set(block["cells"]) == set(SETUPS)
        assert set(block["holm"]["p_adjusted"]) == {
            f"{setup}.{agent}" for setup in SETUPS for agent in AGENTS
        }
        for setup in SETUPS:
            assert set(block["cells"][setup]) == set(AGENTS)
            assert set(block["per_setup_holm"][setup]["p_adjusted"]) == {
                f"{setup}.{agent}" for agent in AGENTS
            }
    assert "C" in result["primary"]["lstm"]
    assert set(result["primary"]["lstm"]["C"]) == {"seed_0", "seed_1"}
    assert "lstm" not in result["primary"]["seed_0"]["cells"]["C"]


def test_secondary_columns_have_registered_shapes(analysis):
    result, _ = analysis
    secondary = result["secondary"]
    assert set(secondary) >= {
        "block_grid",
        "r0_test",
        "seed_mean",
        "hac",
        "jobson_korkie",
        "per_run",
        "autocorrelation",
    }
    for setup in SETUPS:
        for agent in AGENTS:
            grid = secondary["block_grid"][setup][agent]["blocks"]
            assert set(grid) == {str(b) for b in market_a0.BLOCK_GRID}
            for key, entry in grid.items():
                assert entry["l"] == 64 // int(key)
                assert entry["few_blocks"] is (entry["l"] < 20)
            r0 = secondary["r0_test"][setup][agent]["blocks"]
            assert len(r0) == 7
            assert r0[-1]["kind"] == "automatic"
            assert sum(entry["kind"] == "grid" for entry in r0) == 6
            assert "z" in secondary["jobson_korkie"][setup][agent]
            assert "delta_m" in secondary["hac"][setup][agent]
            assert len(secondary["autocorrelation"][setup][agent]["autocorrelations"]) == 5
            assert math.isfinite(secondary["autocorrelation"][setup][agent]["eta"])
        assert secondary["seed_mean"][setup]["a2c"]["n_seeds"] == 5
    assert secondary["per_run"]["n_runs"] == 80
    assert secondary["per_run"]["n_drl"] == 75
    assert secondary["per_run"]["n_lstm"] == 5
    assert secondary["r0_test"]["C"]["lstm"]["family"] is False


def test_holm_stability_labels_are_consistent(analysis):
    result, _ = analysis
    stability = result["primary"]["stability"]
    assert stability["unresolved_cells"] == [
        cell for cell, entry in stability["cells"].items() if entry["unresolved"]
    ]
    for cell, entry in stability["cells"].items():
        if entry["unresolved"]:
            assert entry["resolved_reject"] is False
        else:
            assert entry["resolved_reject"] is (
                market_a0._below(entry["holm_adjusted"][0])
                and market_a0._below(entry["holm_adjusted"][1])
            )


def test_power_and_mintrl_use_the_registered_multipliers(analysis):
    result, _ = analysis
    power = result["power"]
    assert power["n_tests"] == 15
    assert power["mde80_multiplier"] == pytest.approx(2.4865, abs=5e-4)
    assert power["mde80_holm_multiplier"] == pytest.approx(3.5547, abs=5e-4)
    cell = power["by_cell"]["B"]["ddpg"]
    se = cell["se_primary_annual"]
    assert cell["mde80"] == pytest.approx(power["mde80_multiplier"] * se)
    assert cell["mde80_holm_first_bar"] == pytest.approx(
        power["mde80_holm_multiplier"] * se
    )
    assert cell["implied_edge"] == pytest.approx(
        market_a0.V1_PRINTED_SHARPE["ddpg"] - cell["one_over_n_sharpe"]
    )
    mintrl = result["mintrl"]
    assert set(mintrl["excess_cells"]) == {
        f"{setup}.{agent}" for setup in SETUPS for agent in AGENTS
    }
    for agent in AGENTS:
        assert set(mintrl["v1"][agent]["by_moments"]) == {"normal", "A", "B", "C"}
        assert set(mintrl["v1"][agent]["by_moments"]["normal"]) == {
            "zero",
            "one_over_n_B",
            "spy",
        }


def test_stepm_spa_runs_exactly_when_an_unadjusted_p_is_below_five_percent(analysis):
    result, _ = analysis
    unadjusted = result["primary"]["seed_0"]["holm"]["p_unadjusted"]
    unadjusted.update(result["primary"]["seed_1"]["holm"]["p_unadjusted"])
    triggered = any(
        value is not None and value < 0.05 for value in unadjusted.values()
    )
    stepm = result["stepm_spa"]
    assert stepm["triggered"] is triggered
    if triggered:
        for setup in SETUPS:
            assert "block_j" in stepm[setup]
            assert set(stepm[setup]["stepm"]) == set(AGENTS)
            assert "p" in stepm[setup]["spa_c"]
    else:
        assert "note" in stepm


def test_json_is_strictly_serialisable(analysis):
    result, primary = analysis
    assert json.dumps(result, allow_nan=False, sort_keys=True)
    assert json.dumps(json.loads(primary.read_text()), allow_nan=False)
    payload = json.loads(json.dumps(result))
    assert payload["schema"] == "a0-market-v1"
    assert payload["primary"]["boot"] == 40


def test_mintrl_formula_inverts_probabilistic_sharpe():
    rng = np.random.default_rng(3)
    r = rng.normal(0.001, 0.01, 2_000)
    sr = market_a0._sharpe_period(r)
    skew, kurt = market_a0._sample_moments(r)
    sessions = market_a0._mintrl(sr, skew, kurt, sr_star=0.0)
    assert sessions is not None and sessions > 1
    denom = 1.0 - skew * sr + (kurt - 1.0) / 4.0 * sr**2
    z = sr * math.sqrt(sessions - 1.0) / math.sqrt(denom)
    assert NormalDist().cdf(z) == pytest.approx(0.95, abs=1e-12)
    assert market_a0._mintrl(sr, skew, kurt, sr_star=sr) is None


def test_input_validation():
    curves = synthetic_curves(T=32, n_seeds=2)
    del curves["A"]["1/N"]
    with pytest.raises(ValueError, match="1/N"):
        market_a0._prepare(curves)
    curves = synthetic_curves(T=32, n_seeds=2)
    curves["B"]["ppo"] = curves["B"]["ppo"][:, :-1]
    with pytest.raises(ValueError, match="T="):
        market_a0._prepare(curves)
    curves = synthetic_curves(T=32, n_seeds=2)
    curves["A"]["a2c"] = np.full_like(curves["A"]["a2c"], np.nan)
    with pytest.raises(ValueError, match="NaN"):
        market_a0._prepare(curves)


def _r0_sac_b():
    equity = json.loads(
        (
            ROOT
            / "reports/r0-wang-zhang-2026/evidence/paper-2021-share-env-equity.json"
        ).read_text()
    )

    def daily(values):
        values = np.asarray(values, dtype=float)
        return values[1:] / values[:-1] - 1.0

    runs = [
        daily(run["equity"])
        for run in equity["runs"]
        if not run["turbulence_rule"] and run["agent"] == "sac"
    ]
    return np.mean(runs, axis=0), daily(equity["equal_weight_buy_and_hold"])


def test_r0_sac_b_known_p_value():
    agent, benchmark = _r0_sac_b()
    result = market_a0.r0_bootstrap(
        agent, benchmark, block=8, n_boot=2_000, seed=0
    )
    assert result["p"] == pytest.approx(266 / 2001, abs=1e-15)
    assert result["delta"] == pytest.approx(0.2195, abs=5e-5)
    assert result["draws"].size == 2_000


def test_jobson_korkie_sac_b_known_value():
    agent, benchmark = _r0_sac_b()
    result = market_a0.jobson_korkie(agent, benchmark)
    assert result["z"] == pytest.approx(1.0331, abs=5e-5)
    assert result["p"] == pytest.approx(0.1508, abs=5e-5)


def _ar1(seed, *, warm_draws=0, n=20_000, phi=0.5):
    """The planning prototype's stream: seed 12345 after two 504-draws."""
    rng = np.random.default_rng(seed)
    for _ in range(warm_draws):
        rng.normal(size=504)
    innovations = rng.normal(size=n)
    values = np.zeros(n)
    for i in range(1, n):
        values[i] = phi * values[i - 1] + innovations[i]
    return values


def test_pw_block_length_ar1_matches_the_prototype_stream():
    ar = _ar1(12345, warm_draws=2)
    b_hat, b_int = market_a0.pw_block_length(ar)
    assert b_hat == pytest.approx(36.760949805070894, abs=1e-6)
    assert b_int == 37
    analytic = (1.5 * (2 * 0.5 / (1 - 0.5**2)) ** 2) ** (1 / 3) * 20_000 ** (1 / 3)
    assert abs(b_hat - analytic) / analytic < 0.05

    # Recorded for the pre-run addendum: a fresh default_rng(0) gives 35.5886,
    # 5.35% below the analytic value and outside the registered 5% band; a
    # fresh default_rng(12345) gives 36.7310.  Only the prototype's stream
    # (12345 after its two 504-draws) gives the registered 36.7609498.
    assert market_a0.pw_block_length(_ar1(0))[0] == pytest.approx(
        35.58862441404085, abs=1e-9
    )
    assert market_a0.pw_block_length(_ar1(12345))[0] == pytest.approx(
        36.730992273369914, abs=1e-9
    )


def test_optional_v1_sharpe_flow_to_power_and_mintrl(tmp_path):
    custom = {agent: 1.0 + index / 10.0 for index, agent in enumerate(AGENTS)}
    result = market_a0.time_analysis(
        synthetic_curves(T=64, n_seeds=2),
        boot=5,
        seeds=(0, 1),
        primary_path=tmp_path / "primary.json",
        v1_sharpe=custom,
    )
    assert result["v1_sharpe"] == custom
    for setup in SETUPS:
        for agent in AGENTS:
            assert (
                result["power"]["by_cell"][setup][agent]["v1_printed_sharpe"]
                == custom[agent]
            )
            assert result["mintrl"]["v1"][agent]["printed_sharpe"] == custom[agent]
    assert market_a0.V1_PRINTED_SHARPE["ddpg"] == 1.38


def test_studentised_cbb_shapes_and_joint_alignment():
    rng = np.random.default_rng(1)
    T = 64
    a = rng.normal(0.001, 0.01, T)
    b = rng.normal(0.0005, 0.01, T)
    single = market_a0.studentised_cbb(a, b, block=4, n_boot=200, seed=0)
    assert single["t_star"].shape == (200,)
    assert single["delta_star"].shape == (200,)
    assert single["ci95"][0] < single["ci95"][1]
    assert 0.0 < single["p"] <= 1.0

    joint = market_a0.joint_studentised_cbb(
        {"a": a, "a2": a}, b, block=4, n_boot=200, seed=0
    )
    assert np.array_equal(joint["a"]["t_star"], joint["a2"]["t_star"])
    assert np.array_equal(joint["a"]["delta_star"], joint["a2"]["delta_star"])

    labels = ["a", "a2"]
    t_obs = {label: joint[label]["t_obs"] for label in labels}
    t_star = np.vstack([joint[label]["t_star"] for label in labels])
    delta_m = np.array([joint[label]["delta_m"] for label in labels])
    delta_star = np.vstack([joint[label]["delta_star"] for label in labels])
    se = np.array([joint[label]["se"] for label in labels])
    combined = market_a0.stepm_spa(
        t_obs, t_star, delta_m, delta_star, se, labels, n_boot=200, T=T
    )
    assert set(combined) == {"stepm", "spa_c"}
    assert 0.0 < combined["stepm"]["a"]["p_adjusted"] <= 1.0
    assert 0.0 < combined["spa_c"]["p"] <= 1.0


@pytest.mark.skipif(os.environ.get("A0_FULL") != "1", reason="A0_FULL is not set")
def test_primary_test_size_is_in_the_registered_band():
    rng = np.random.default_rng(0)
    mean = np.array([0.07, 0.07])
    covariance = np.array([[1.0, 0.96], [0.96, 1.0]])
    rejections = 0
    for i in range(1_000):
        draws = rng.multivariate_normal(mean, covariance, size=504)
        result = market_a0.studentised_cbb(
            draws[:, 0], draws[:, 1], n_boot=1_999, seed=i
        )
        rejections += int(result["p"] < 0.05)
    rate = rejections / 1_000
    assert 0.03 <= rate <= 0.08, rate


def test_power_mde_and_lo_helpers():
    se = 0.25
    edge = 0.5
    assert market_a0.mde_80(se) == pytest.approx(2.4865 * se, abs=5e-4)
    assert market_a0.mde_80(se, tests=15) == pytest.approx(3.5547 * se, abs=5e-4)
    expected = NormalDist().cdf(
        edge / se - NormalDist().inv_cdf(0.95)
    )
    assert market_a0.power_against_edge(edge, se) == pytest.approx(expected)
    assert math.isnan(market_a0.power_against_edge(-0.1, se))

    rng = np.random.default_rng(0)
    white = rng.normal(size=4_000)
    out = market_a0.autocorrelation_lo(white)
    assert len(out["autocorrelations"]) == 5
    assert out["eta"] == pytest.approx(math.sqrt(252), abs=0.5)
