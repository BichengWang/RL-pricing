"""Known-item checks for R7 A0's record extraction (registration section 10.3).

These tests read the committed 2021 git objects only.  They train nothing and
run no backtest.  A shallow checkout cannot pass vacuously: when the full
history is absent the file is skipped, unless CI=true, when it fails.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
A0 = ROOT / "reports/r7-wang-zhang-retest/evidence/a0"
if str(A0) not in sys.path:
    sys.path.insert(0, str(A0))

HAS_HISTORY = subprocess.run(
    ["git", "-C", str(ROOT), "cat-file", "-e", "848a611"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
).returncode == 0

if not HAS_HISTORY and os.environ.get("CI") == "true":
    pytest.fail(
        "test_a0_records.py needs the full 2021 history; "
        "CI must checkout with fetch-depth: 0",
        pytrace=False,
    )

pytestmark = pytest.mark.skipif(
    not HAS_HISTORY,
    reason="2021 git history absent (shallow checkout); run in a full clone",
)

import git_records as gr  # noqa: E402


@pytest.fixture(scope="module")
def records() -> dict:
    return gr.build_records(ROOT)


def _cells(records: dict, table: str) -> dict[tuple[str, str], dict]:
    out = {}
    for row in records["tables"][table]["rows"]:
        for cell in row["cells"]:
            out[(row["row"], cell["column"])] = cell
    return out


def test_registered_blobs_are_present(records: dict) -> None:
    blobs = records["blobs"]
    assert len(blobs) == 22
    assert blobs["848a611:rl_portfolio_trading.ipynb"]["blob"] == (
        "4c6c974f39afec9f0bc87e99d4b265f41bd7a425")
    assert blobs["2c4428f:rl_portfolio_trading.ipynb"]["blob"] == (
        "553e10b21b175e3187d5d9009f0fe6126fe6a54b")
    assert blobs["e2c342b:LSTM_prediction.ipynb"]["blob"] == (
        "81d8c547fb63102d45b52f962d0c8926413185ce")
    assert blobs["2c4428f:README.md"]["sha256_bytes"]


def test_table4_stored_trained_once_values(records: dict) -> None:
    cells = _cells(records, "table4")
    ddpg = {
        "annual_return": "0.555118",
        "cumulative_return": "1.422632",
        "sharpe": "1.384265",
        "max_drawdown": "-0.335161",
    }
    for column, expected in ddpg.items():
        assert Decimal(cells[("DDPG", column)]["stored"]) == Decimal(expected)
    assert Decimal(cells[("TD3", "sharpe")]["stored"]) == Decimal("1.368851")
    assert Decimal(cells[("SAC", "sharpe")]["stored"]) == Decimal("1.326743")
    # The six-decimal values live in 2c4428f cell 51.
    assert cells[("TD3", "sharpe")]["source"]["commit"] == "2c4428f"
    assert cells[("TD3", "sharpe")]["source"]["cell"] == 51
    assert cells[("SAC", "sharpe")]["source"]["cell"] == 51


def test_table4_and_table3_trace_counts(records: dict) -> None:
    table4 = records["tables"]["table4"]
    table3 = records["tables"]["table3"]
    assert table4["total"] == 72
    assert table3["total"] == 63
    assert table3["match_count"] == 63
    assert table3["mismatches"] == []

    # Registered most-decimals rule unchanged: 70 of 72.
    assert table4["match_count"] == 70
    mismatches = {(m["row"], m["column"]) for m in table4["mismatches"]}
    assert mismatches == {
        ("DDPG (retrained)", "max_drawdown"),
        ("TD3", "max_drawdown"),
    }
    # K14's 71/72 accepts the three-decimal TEAR-SHEET copy for TD3; the
    # DDPG (retrained) erratum matches no stored copy.
    assert table4["k14_match_count"] == 71
    k14 = {(m["row"], m["column"]) for m in table4["k14_mismatches"]}
    assert k14 == {("DDPG (retrained)", "max_drawdown")}
    td3 = next(m for m in table4["mismatches"]
               if m["row"] == "TD3" and m["column"] == "max_drawdown")
    assert td3["copy_that_matches"]["cell"] == 58
    assert td3["copy_that_matches"]["format"] == "html"


def test_ddpg_retrained_scan(records: dict) -> None:
    scan = records["ddpg_retrained_scan"]
    expected = {
        "4ceee79d6ae46ac47a7effcd898f107ecc0091cc",
        "6a9a0e122cbc436bdee380a663b5e90cfbb94429",
        "9279041ff12b7177c7c640ae4d53d80df46196c8",
        "9bec32e15e02bd5f927baaa6c60422e104fe078e",
        "a6330db2dd4636d1af4010c3bc38639ee5fa211a",
        "c67eb161ba23019b7dbd46f27d0e39f593f5a2cb",
        "d2f4ed3ff05e5feeeb4531176f94c5c1ae8df6a1",
    }
    assert set(scan["found_blobs"]) == expected
    assert scan["found_count"] == 7
    assert scan["matches_expected"] is True
    assert len(scan["notebook_path_blobs"]) == 5
    assert len(scan["checkpoint_path_only_blobs"]) == 2
    for block in scan["found"]:
        assert round(block["max_drawdown_percent"], 3) == -27.696
        assert block["annual_return"] == "29.823%"


def test_spy_and_reference_points(records: dict) -> None:
    refs = records["references"]
    assert Decimal(refs["spy"]["annual_return"]) == Decimal("0.244922")
    assert Decimal(refs["spy"]["sharpe"]) == Decimal("0.997196")
    assert Decimal(refs["spy"]["max_drawdown"]) == Decimal("-0.337173")
    assert refs["spy"]["get_baseline_spy_calls"] == 2
    assert refs["spy"]["skew"] == "NaN"
    assert refs["spy"]["kurtosis"] == "NaN"

    # K17: 1/N 65.33% cumulative (28.52% a year); basket 91.26% (38.21%).
    assert round(refs["one_over_n"]["cumulative_return"] * 100, 2) == 65.33
    assert round(refs["one_over_n"]["annual_return"] * 100, 2) == 28.52
    assert round(refs["basket_100_shares_each"]["cumulative_return"] * 100, 2) == 91.26
    assert round(refs["basket_100_shares_each"]["annual_return"] * 100, 2) == 38.21
    assert refs["cash"]["cumulative_return"] == 0.0
    assert refs["cash"]["annual_return"] == 0.0
    assert refs["cash"]["sharpe"] is None
    assert refs["cash"]["max_drawdown"] is None

    # Four anchors, no daily closes: 1/N and the basket publish levels only.
    for key in ("one_over_n", "basket_100_shares_each"):
        assert refs[key]["sharpe"] is None
        assert refs[key]["max_drawdown"] is None
        assert "no stored daily" in refs[key]["unavailable_reason"]


def test_session_history_and_k16(records: dict) -> None:
    sessions = {s["id"]: s for s in records["history"]["sessions"]}
    assert set(sessions) == {"S1", "S2", "S3", "S4", "S5", "S6",
                             "RS1", "RS2", "RS3", "RS4", "RS5", "RS6",
                             "RS7", "RS8", "RS9"}
    s3 = {a["agent"]: a for a in sessions["S3"]["agents"]}
    assert Decimal(s3["a2c"]["annual_return"]) == Decimal("0.269491")
    assert Decimal(s3["a2c"]["sharpe"]) == Decimal("0.932570")
    assert Decimal(s3["ppo"]["annual_return"]) == Decimal("0.191074")
    assert Decimal(s3["ppo"]["sharpe"]) == Decimal("0.782907")

    ddpg_annual = {
        "S1": sessions["S1"]["agents"][2]["annual_return"],
        "S2": sessions["S2"]["agents"][2]["annual_return"],
        "S4": sessions["S4"]["agents"][0]["annual_return"],
        "S6": sessions["S6"]["agents"][2]["annual_return"],
    }
    assert Decimal(ddpg_annual["S1"]) == Decimal("0.433536")
    assert Decimal(ddpg_annual["S2"]) == Decimal("0.457158")
    assert ddpg_annual["S4"] == "38.528%"
    assert Decimal(ddpg_annual["S6"]) == Decimal("0.555118")

    k16 = records["checks"]["K16"]["ddpg_session_sharpes"]
    assert [(x["session"], x["sharpe"]) for x in k16] == [
        ("S1", "1.380355"), ("S2", "1.487889"),
        ("S4", "1.27"), ("S6", "1.384265")]

    readme = records["history"]["readme"]
    assert readme["line"] == 2
    assert readme["text"] == "We beat 90% portfolio managers."


def test_one_pass_and_80_step_trials(records: dict) -> None:
    one_pass = records["history"]["one_pass_ddpg"]
    assert one_pass["annual_return"] == "38.394%"
    assert one_pass["sharpe"] == "1.36"
    assert one_pass["code_cells"]["33"]["total_timesteps_1"] is True
    assert one_pass["code_cells"]["34"]["total_timesteps_1"] is True
    assert one_pass["td3_tear_sheet"]["annual_return"] == "18.982%"

    sac = records["history"]["sac_80"]
    assert sac["total_timesteps_80"] is True
    assert sac["annual_return"] == "13.606%"
    assert sac["sharpe"] == "0.65"
    assert sac["max_drawdown"] == "-32.546%"


def test_trial_counts_and_variances(records: dict) -> None:
    trials = records["trial_counts"]
    assert trials["per_agent_valid_once_trained"] == {
        "a2c": 5, "ppo": 5, "ddpg": 4, "td3": 3, "sac": 4}
    assert trials["once_trained_total"] == 21
    assert trials["rolling_raw_count"] == 30
    assert trials["rolling_distinct_count"] == 23
    assert len(trials["rolling_repeats"]) == 7
    assert trials["scored_total"] == 46

    variances = trials["variances"]
    # K22: Var-1 = 1/T; Var-3 from DDPG's four sessions; Var-4 from all 20.
    assert variances["T"] == 504
    assert variances["var1"] == pytest.approx(1 / 504)
    ddpg_var3 = variances["var3"]["ddpg"]
    assert ddpg_var3["n"] == 4
    assert [round(x, 6) for x in ddpg_var3["annualised_sharpes"]] == [
        1.380355, 1.487889, 1.27, 1.384265]
    assert ddpg_var3["per_period_variance"] / variances["var1"] == pytest.approx(
        0.016, abs=0.001)
    assert variances["var4"]["n"] == 20
    assert variances["var4"]["per_period_variance"] / variances["var1"] == pytest.approx(
        0.2231, abs=1e-3)
    var4_inputs = {(x["session"], x["agent"]): x
                   for x in variances["var4"]["inputs"]}
    assert var4_inputs[("S6", "td3")]["sharpe"] == "1.368851"
    assert var4_inputs[("S6", "sac")]["sharpe"] == "1.326743"
    assert var4_inputs[("S6", "td3")]["source"].startswith("2c4428f")
    assert var4_inputs[("S5", "a2c")]["sharpe"] == "1.01"
    assert variances["var2"]["per_agent"]["ddpg"]["per_period_variance"] / variances["var1"] == pytest.approx(
        0.061, abs=0.001)


def test_cap_values_are_exactly_the_d11_set(records: dict) -> None:
    cap = records["references"]["cap"]
    assert cap["amzn_usd"] == 153913.00
    assert cap["nvda_usd"] == 13541.98
    assert cap["basket_usd"] == 335358.52
    assert cap["amzn_share"] == 0.459
    assert set(cap) == {"amzn_usd", "nvda_usd", "basket_usd", "amzn_share",
                        "shares_each", "note"}

    # D11: history.json records the state vectors by blob/cell/sha256, never
    # the prices.  The four published cap values above are the only ones.
    for record in records["state_vectors"]:
        assert set(record) == {"blob", "cell", "output_index", "sha256",
                               "printed_length", "state_count",
                               "state_sha256", "chosen_for_references"}
        assert len(record["state_sha256"]) == record["state_count"]
    blob = json.dumps(records["state_vectors"])
    for price in ("1539.1300048828125", "3256.929931640625",
                  "135.4197998046875", "522.0198364257812",
                  "132.26734924316406", "38.439735412597656"):
        assert price not in blob


def test_facts_are_available(records: dict) -> None:
    facts = records["facts"]
    assert facts["C60"]["get_baseline_spy_calls"] == 2
    assert facts["C60"]["flag"].startswith("supported:")
    assert facts["C61"]["alpha_beta_cell_count"] == 24
    assert facts["C70"]["stored"] == "-27.696%"
    assert facts["C70"]["printed"].replace("\\%", "%") == "-33.52%"
    assert facts["C70"]["scan_count"] == 7
    c85 = facts["C85"]
    assert c85["supported"] is True
    assert c85["only_buffer_size_differs"] is True
    assert c85["different_keys"] == {
        "buffer_size": {"S5": 100000, "S6": 10000}}
    assert c85["common_values"] == {"batch_size": 128, "learning_rate": 0.0005}
    assert c85["retraining_one_configuration"] is True
    assert c85["retraining_slices"] == ["2019-01-01", "2020-01-01"]
    assert c85["retraining_loop_reuses_model_kwargs"] is True
    assert c85["retraining_only_initial_amount_changes"] is True
    assert c85["retraining_source_cells"] == {
        "ddpg_params": 29, "train_and_predict": 28, "rolling_predict": 27,
        "slices": 22, "ddpg_call": 33}
    assert c85["ddpg_retrained_annual_return"] == "29.823%"
    assert c85["ddpg_get_model_kwargs"]["S6"]["buffer_size"] == 10000
    assert c85["ddpg_get_model_kwargs"]["S1"]["buffer_size"] == 50000
    assert "trace/precision mismatch" in facts["TD3_drawdown_precision"]["classification"]
    conflict = records["checks"]["section_7_6_conflict"]
    assert conflict is not None
    assert conflict["literal_six_decimal_count"] == 70
    assert conflict["k14_any_copy_count"] == 71


def test_history_json_is_serialisable(records: dict, tmp_path: Path) -> None:
    path = tmp_path / "history.json"
    gr.write_history(records, path)
    loaded = json.loads(path.read_text(encoding="utf-8"))
    assert loaded["schema"] == gr.SCHEMA
    assert "timestamp" not in json.dumps(loaded).lower()
