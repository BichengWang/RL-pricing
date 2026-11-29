# R7 pre-registration — POST HOC: an analysis-only re-reading of Wang & Zhang (arXiv:2609.31870v1) from committed records

> **POST HOC, ANALYSIS ONLY.** This file registers A0, an analysis of records
> already committed to this repository and its git history. A0 trains
> nothing, runs no backtest and downloads nothing. Every reading it defines is
> post hoc: R0's records, the 2019–2020 window and the stored 2021 outputs had
> been examined, and the values listed in §3.1 were known, before this file
> was written (§1). It is registered before its code, on 2026-11-29, in its own
> docs-only pull request: no A0 script or output may be committed before it
> merges, and the observation files of §5.4, committed with it, are not A0
> code. The git commit time of this file is therefore evidence that the
> analysis was fixed before its code, not before the data were seen. A0's
> readings describe v1's printed values against R0's seed distributions and
> against stored 2021 outputs. They are not verdicts of a test registered
> before the runs, and they are never called "pre-registered" or
> "confirmatory". The lab-rule symbol (✗ when no seed reaches v1's value, the
> rule R0's verdicts used) is printed beside every reading. The deviations
> from `.plan/lab-protocol.md` are listed in §15.

## Decisions this file rests on

**Decided by the owner on 2026-11-29** ([`.plan/decisions.md`](../../.plan/decisions.md),
the entry of that date, which decided rows 13 to 16 of
[`WHITEBOARD.md`](../../WHITEBOARD.md)):

| # | Decision | Where it is used here |
| --- | --- | --- |
| 1 | P2.6 is arXiv v2 only, on existing evidence, with no new runs; stage 2 is dropped. v2 does not post without A0 | Summary; §1; §2; §8.5; §17 |
| 2 | A0 is report R7, `r7-wang-zhang-retest`, which holds only A0: this registration, its code and its outputs | File location; §1; §10; §11 |
| 3 | No further wait before this registration merges under R7 and v2 posts | §17 |
| 4 | Forward retraining and the other claims R0 did not test stay untested, and v2 says so; the forecast (LSTM) strategy is not re-tested | §2; §7.2 |

**Defaults that remain this file's own.** The owner has not decided these.
Rows 5 and 6 follow the recommended option of an open whiteboard row, and
row 7 is this file's answer to whiteboard row 6, which is open and lists no
options; a different choice changes the items named. Rows 8 and 9 followed
whiteboard rows 21 and 20, which the decision of 2026-11-29 made moot, and
are kept as this file's own. Rows 10 to 15 come from the list of decisions in
the private notes, which are not in the repository.

| # | Default | Whiteboard row | Where it is used here |
| --- | --- | --- | --- |
| 5 | R7's December work (its code, run and outputs) is an explicit exception to the one-report-a-month cap, recorded in `.plan/decisions.md` | 18 (a), open | §17; D15 |
| 6 | What v2 and R7 cite from the private notes is published with its sources in R7's `evidence/`, after this file merges and before A0's code. The planning computations and checks made before this file are committed with it in `reports/r7-wang-zhang-retest/prereg-observations/`, as R2 did, whatever row 17's answer (§5.4) | 17 (b), open | "Sources outside the repository"; §5.4 |
| 7 | The seed-averaged series is the estimand of the family against 1/N; the per-seed mean must also show an edge for ✅; both printed | 6, open | §7.2; §8.1; D16 |
| 8 | 1/N is the primary baseline; the risk-free rate is 0 on 2019–2020 | – | §6; §7.2 |
| 9 | The LSTM series stays outside the family | – | §2; §7.2 |
| 10 | One rulebook: the level-cell rule of §8.1, with the conjoint ✗, an edge required for every ✅, deviations declared, the lab symbol printed beside. The rule is taken from the design of the dropped stage 2 (§15) | – | §8.1; §15 |
| 11 | R0 is restated as post hoc evidence; R0's verdicts, `preregistration.md` and `claims.json` are not edited; C-05, C-69, C-81 and C-89 read "withdrawn", not "refuted" | – | §3.2; §8.5 |
| 12 | The 2021 run history is disclosed in full, including the 2021 README line, in one neutral sentence | – | §7.6 (A0.2); §11 |
| 13 | The 2021 notebooks are cited by commit and blob | – | §5.2 |
| 14 | The CS230 report is cited and archived outside A0; A0.1 compares v1 with the stored notebook outputs only | – | §7.6 (A0.1); §16 |
| 15 | Alpha is shown in both conventions, labelled, with conversions | – | §7.5 |

From the A0 specification, in the private notes, defaults kept unless the
private notes changed them; each is restated in §16:

| # | Default relied on | Restated in §16 |
| --- | --- | --- |
| 16 | Setup B is the headline setup; A and C are printed beside it | D3 |
| 17 | "Better risk–return balance" means a shallower drawdown than DDPG, accepted as post hoc | D5 |
| 18 | The primary test is the studentised circular block bootstrap at the automatic block, B = 20,000, over 15 cells | D6 |
| 19 | Readings go to `readings.json`, not `claims.json` | D7 |
| 20 | DSR: normal moments; variance max(V, 1/T); markers N = 4, 21, 46 | D8 |
| 21 | Only `v1_cells.json` and the two source hashes are committed; v2's source is under `docs/paper/` | D10 |
| 22 | Cap values published for AMZN, NVDA and the basket totals only, unless the owner rules otherwise (whiteboard row 24, open) | D11 |
| 23 | Laptop outputs are canonical; CI checks them | D14 |
| 24 | The declared deviations from Ledoit and Wolf (§15, 7 and 8) stand; no calibrated block column | D17 |
| 25 | The Jobson–Korkie column cites both its references, checked against their records on 2026-11-29 | D18 |
| 26 | The 2021 run inventory is committed as a labelled derivative | D19 |
| 27 | The size-test band [0.03, 0.08] and the 3-Monte-Carlo-SE reproduction tolerance stand; they change only by an addendum before Step 0 | D20 |
| 28 | The two CI facts (numpy 2.5.3 on Python 3.10; the lock surviving `pip install -e . --no-deps`) are settled by the code PR's first CI run, not here | limits, after the table |

---

Written 2026-11-23, and brought into line with the owner's decisions of
2026-11-29 on that day. Registered 2026-11-29 as
`reports/r7-wang-zhang-retest/preregistration.md`, in its own pull request.
This file is not edited after it merges (§11.3).

**Sources outside the repository.** "The private notes" are the private
notes, which are not in the repository. If row 17 is decided as recommended
(option (b)), the parts of them that this file cites are committed with their
sources in `reports/r7-wang-zhang-retest/evidence/`, after this file merges
and before A0's code.

## Summary

A0 recomputes, from records already committed to this repository and its git
history, what can be said about v1's 2019–2020 claims. It has nine items:

| Item | Content | Where v2 uses it |
| --- | --- | --- |
| A0.1 | Trace of v1's Table 4 (72 cells) and Table 3 (63 cells) to the stored 2021 outputs, and the DDPG (retrained) drawdown erratum | §2 corrections; Table 4 as printed, stored and corrected |
| A0.2 | The 2021 run history and trial counts; the facts behind "individually tuned" | Appendix B |
| A0.3 | R0's seed distributions against v1's level cells: prediction interval, rank, lab symbol, leave-one-out, Friedman test | §6.1; Appendix C |
| A0.4 | Each seed-averaged series against 1/N: the family F-1N and its robustness columns | §6.1 |
| A0.5 | Paired standard error, smallest detectable effect, power, minimum track record length | §6.1 |
| A0.6 | Deflated Sharpe ratio over a grid of trial counts | Appendix B |
| A0.7 | Reference points and the cap's dollar value from the 2021 outputs; the benchmark the code used | §3; Appendix E |
| A0.8 | Conversions between alpha conventions | §3; Appendix C |
| A0.9 | Comparative readings ("highest", "better balance") | Appendix C |

Every A0 result is post hoc. The window, R0's runs and many of A0's statistics
have been examined before (§14). A0 can describe and correct the record. It
cannot test a new hypothesis about how the agents generalise.

One consequence is known now. Under A0's rule, a 95% single-run prediction
interval, v1's 55.51% DDPG annual return lies inside setup B's five-seed
interval [5.258, 55.974] and above the interval in setups A and C (K3). Setup
B is the closest of R0's setups to the notebook behind Table 4. The B reading
is inside by 0.46 pp, with a one-sided predictive p of 0.0263 against the
rule's 0.025 (K19). At R0's annualisation exponent it is inside by 0.33 pp
(K26). Five seeds detect an excess of 4.120 sd with 80% power, and DDPG's
excess in B is 2.99 sd (§9), so "inside" in B
carries little information either way. The withdrawal of the headline in
v2 therefore rests on the 2021 run history (K15), not on R0.

## 1. Status, order, and what was looked at

**What A0 is.** An analysis of committed records, specified here before its
code is written. Its outputs feed arXiv v2 (P2.6, `.plan/paper-v2.md`). It is
the whole of report R7, `r7-wang-zhang-retest`, which holds only A0: this
registration, its code and its outputs (`.plan/decisions.md`, 2026-11-29).
A0 governs no run.

**Order.** This file merges first, in its own docs-only pull request. The A0
code merges second, in a code pull request. The outputs merge third, in their
own pull request, whose message records the code commit, this file's commit
and the hashes of both runs (§11). If any A0 code or output reaches `main`
before this file, A0 is labelled "unregistered" (void condition X3, §13.2).

**What was looked at before this file was written.**

- The 2021 notebooks record evaluations on the test window of every
  configuration they hold: six once-trained sessions plus an 80-step SAC
  trial, nine rolling sessions, and LSTM backtests (the 2021 run inventory,
  §5.4).
- R0 wrote its rule after its runs (`reports/r0-wang-zhang-2026/preregistration.md`, banner).
- The research round of 2026-11-21 and 2026-11-22 read the 2021 notebooks in
  git history, recomputed R0's numbers, and computed leave-one-out readings,
  block grids, the Jobson–Korkie statistic, paired standard errors, the
  Friedman test, deflated-Sharpe break-even counts and alpha conversions.
- The design round computed prediction-interval widths and seed-swap noise.
- The planning script of the A0 specification computed every
  prediction-interval reading and leave-one-out reading of annual return and
  Sharpe (K3, K4), the paired standard errors and the minimum-track-record
  values (K18). Two deflated-Sharpe values were worked out by hand (K12).
- Checks of the specification computed the predictive p of every level cell,
  the drawdown intervals, the comparative readings, the deflated-Sharpe grids,
  the readings of C-93 and C-94, the estimand gap, the common-exponent values,
  the C-61 arithmetic and the Friedman test on both rankings (K10, K19–K27).
- Checks of this file, on 2026-11-23, recomputed R0's test for SAC in B
  at 2,000 and 20,000 resamples, the Jobson–Korkie statistic, both Friedman
  rankings, the best seed per agent in A, the scan rule of §5.2, the stored
  values of §7.4, SPY's 2021 statistics, the 2021 README line, the one-pass
  DDPG cells and the 80-step SAC trial (K7, K8, K10, K14, K15, K17;
  `registration_checks.out`).
- On 2026-11-29 the planning and check scripts of §5.4 were run again from
  the repository root to regenerate their outputs. Every printed value other
  than wall times equals the first computation (§5.4).

All of these are listed in §3.1 as known. The planning and check scripts,
with their outputs, are committed with this file (§5.4). The other
computations are in the private notes, which are not in the repository. Nothing was trained or backtested,
and no committed file was changed.

**What no one has computed.** U1–U8 in §3.2: the studentised family, the
automatic block lengths, the analytic columns at every cell, the per-run tests
at B = 20,000, the minimum track record of the excess series and the
autocorrelations. Also: the seed-mean estimand's bootstrap p, the leave-one-out
readings of −MDD, and the 2021 values A0 parses afresh. Every input of the
reading rules of §8 is known (§3.1) except four: F-1N's Holm decisions and the
seed-mean intervals, which enter only the ✅ condition of §8.1; the registered
standard errors, which enter C-93's reading; and the leave-one-out readings of
−MDD, which are printed beside the symbols. A0's symbols therefore carry
almost no predictive weight; its time-series columns carry what there is.

## 2. Question, and the claims of v1 it addresses

**Question.** What can be said about v1 from committed records alone?

The claims are quoted verbatim from v1's LaTeX source (`main.tex`, sha256
`30995e9c7d0c835037c335ba3558b82f505002da6d1b5e4e87373c19b5475bb3`), with
their ids in v2's claim ledger (Appendix A of the v2 draft).

| Ledger id | `main.tex` line | Verbatim | Parts A0 addresses (item) |
| --- | --- | --- | --- |
| C-05 | 63 | "DDPG achieves the highest annual return (55.5\%), Sharpe ratio (1.38), and alpha (0.22)" | level of 55.5% and 1.38 (A0.3); "highest" annual return and Sharpe (A0.9); alpha 0.22 converted between conventions only (A0.8) |
| C-07 | 63 | "TD3 and SAC offer a better risk--return balance, with Sharpe ratios of 1.37 and 1.33 and maximum drawdowns of about 25\%." | levels through C-71 and C-73 (A0.3); "better balance" (A0.9) |
| C-65 | 318 | "A2C & 20.47\% & 45.23\% & 0.82 & $-31.11\%$ & $-0.03$ & 1.02" | annual return, Sharpe and drawdown levels (A0.3); trace (A0.1) |
| C-67 | 321 | "PPO & 27.89\% & 63.71\% & 1.09 & $-25.33\%$ & 0.05 & 0.91" | as C-65 |
| C-69 | 324 | "DDPG & \bestcell{55.51\%} & \bestcell{142.26\%} & \bestcell{1.38} & $-33.52\%$ & \bestcell{0.22} & 1.24" | as C-65 |
| C-70 | 325 | "DDPG (retrained) & 29.82\% & 68.72\% & 1.09 & $-33.52\%$ & 0.04 & 1.02" | fidelity of the drawdown cell (A0.1); the other cells for fidelity only |
| C-71 | 327 | "TD3 & 42.00\% & 101.93\% & 1.37 & $-25.24\%$ & 0.18 & 0.89" | as C-65 |
| C-73 | 330 | "SAC & 38.95\% & 93.32\% & 1.33 & $-24.19\%$ & 0.15 & 0.90" | as C-65 |
| C-81 | 340 | "DDPG attains the highest annual return (55.51\%), cumulative return (142.26\%), Sharpe ratio (1.38), and alpha (0.22)" | "highest" annual return and Sharpe (A0.9). Cumulative return is a monotone function of annual return over a fixed window, so it gets no separate reading [INFERENCE]. Alpha is not addressed |
| C-83 | 340 | "TD3 and SAC offer a better balance between return and risk, with Sharpe ratios of 1.37 and 1.33 and maximum drawdowns of $-25.24\%$ and $-24.19\%$, respectively." | as C-07 |
| C-85 | 342 | "In our experience, DDPG is difficult to tune to a suitable configuration for every retraining window, which may explain the gap between the individually tuned, once-trained DDPG and its retrained counterpart." | run-history fact (A0.2) |
| C-89 | 350 | "On the 2019--2020 test period, the DRL agents achieved the highest returns, led by DDPG with a 55.51\% annual return" | as C-05, return part |
| C-93 | 352 | "The test period covers only two years (2019--2020), which include both a strong bull market and the COVID-19 crash of early 2020, so the results may not generalize to other market regimes." | the window's power (A0.5) |
| C-94 | 352 | "Finally, DRL performance is known to be sensitive to random seeds and hyperparameters, and we do not report variability across runs." | seed dispersion (A0.3) |
| C-51 | 267 | "$a \in \{-k, \dots, -1, 0, 1, \dots, k\}$, where $k$ is the maximum number of shares per trade" | v1 does not state k; the 2021 code sets hmax = 100. Dollar value of the 100-share cap at 2019-01-02 at 2021 price levels (A0.7) |
| C-60 | 304, 309 | "with the S\&P~500 index as the benchmark" / "the benchmark is the S\&P~500" | fidelity: the code used SPY (A0.7) |
| C-61 | 304 | "alpha and beta are the intercept and slope of a regression of strategy returns on benchmark returns" | convention: compounded daily intercept (A0.8) |

**Not read against any distribution by A0.**

- The retrained rows C-66, C-68, C-72 and C-74, and the retraining claims C-08
  and C-84 to C-87, except C-85's "individually tuned", which is a fact of the
  run history. Their cells are traced for fidelity (A0.1), and their annual
  returns enter C-94's printed retraining Δ (§8.4), but no run in the
  repository tests retraining. They stay untested (`.plan/decisions.md`,
  2026-11-29), and v2 marks them untested.
- Alpha and beta against the S&P 500 or SPY (C-06, C-82, and the alpha parts
  of C-05 and C-81). No daily SPY series is committed. They stay untested in
  v2.
- The LSTM rows and Table 3. Their cells are traced for fidelity only (A0.1).
  R0's LSTM is a different strategy from v1's (R0 report, Deviation 5).

**Printed and stored values.** Readings use v1's printed values, because they
are the claims as published. Computations use the stored unrounded 2021 values
(A0.1), except where a section names the printed value: the minimum track
record and the power of §7.3 use v1's printed Sharpe ratios, as K18 and §9
were computed. A reading that differs between the two is reported both ways
(§6).

## 3. Known at registration, and predictions

A quantity that is a closed-form function of known values (seed means, sds and
per-seed values in `reports/r0-wang-zhang-2026/evidence/summary.json`, or
stored 2021 scalars) is known, even if no one has printed it. It cannot be a
prediction, because anyone holding those values can compute it exactly. Only
items that need the daily series or block resampling remain predictions; the
values A0 parses afresh from the 2021 blobs are expected to reproduce the K
items (U8). The A0 code must reproduce every K item. A mismatch is
investigated and reported (§13.2).

### 3.1 Known at registration (not predictions)

| # | Item | Value | Source |
| --- | --- | --- | --- |
| K1 | R0 reproduces | `analyze.py` rewrites `tables.md`, `summary.json` and `claims.json` byte for byte; an independent script matches every per-run statistic to below 5e-5 | private notes |
| K2 | Seed distributions | mean ± sd [min, max] for every agent and setup | `reports/r0-wang-zhang-2026/evidence/summary.json`, `per_setup` |
| K3 | Prediction-interval readings of v1's annual return and Sharpe, n = 5 | Annual return: A2C inside / inside / below (A / B / C); PPO inside / inside / above; **DDPG above / inside / above (B: interval [5.258, 55.974], v1 55.51)**; TD3 inside / inside / above; SAC above / inside / above. Sharpe: A2C inside / inside / below; PPO inside throughout; DDPG inside / inside / above; TD3 inside / inside / above; SAC inside throughout | `prereg-observations/a0_planning.out`, block "P2 seed-level multipliers" |
| K4 | Leave-one-out readings, n = 4 | Changes from the n = 5 reading: **DDPG annual return in B turns "above" without seed 3 or seed 4**. PPO annual return in A turns "above" without seed 0. In C: PPO annual return turns "inside" without seed 2, 3 or 4; PPO Sharpe turns "above" without seed 0 or 1; DDPG Sharpe turns "inside" without seed 1; TD3 Sharpe turns "inside" without seed 0, 2, 3 or 4; SAC annual return turns "inside" without seed 1, 2, 3 or 4; SAC Sharpe turns "above" without seed 0. Every other cell keeps its reading under every leave-one-out | `a0_planning.out`, block "P2b leave-one-out" |
| K5 | Lab-rule symbols (maximum of five seeds), A / B / C | annual return of DDPG ✗ ✗ ✗; Sharpe of DDPG ◐ ✗ ✗; TD3 ◐ ◐ ✗; SAC ◐ ◐ ✗; PPO ◐ ◐ ✗; A2C ◐ ◐ ◐ | `reports/r0-wang-zhang-2026/claims.json`; `summary.json`, `verdicts_by_setup` |
| K6 | Lab-rule leave-one-out | without seed 0, DDPG, TD3 and SAC Sharpe in A become ✗; in B, dropping seed 0 turns TD3 ✗ and dropping seed 4 turns PPO ✗ | private notes |
| K7 | R0's unstudentised paired bootstrap against 1/N (B = 2,000, block 8, seed 0) | smallest p 0.133 (SAC B); all 16 p in `summary.json`. SAC B over blocks 1 / 8 / 32 / 63 at B = 20,000: 0.150 / 0.118 / 0.093 / 0.065; SAC A from 0.326 (block 1) to 0.104 (block 63). Monte Carlo range for SAC B over 50 generator seeds 0.1039–0.1384. At seed 0, B = 2,000, block 8, SAC B's p is 0.132934 = 266/2001; at B = 20,000 it is 0.118144 | `summary.json`, `per_setup.share-no-rule.sac.p_value`; private notes; the two seed-0 values in `prereg-observations/registration_checks.out`, block C4 |
| K8 | Jobson–Korkie statistic with Memmel's correction, SAC B | z = 1.033, one-sided p 0.1508 (ρ = 0.9551, T = 504, per-period Sharpe with ddof 1) | private notes; `registration_checks.out`, block C3 |
| K9 | Paired SE of ΔSharpe against 1/N (planning: B = 2,000, block 8) | A 0.345–0.524; B 0.145–0.189; C 0.095–0.168 | `a0_planning.out`, block "P3 paired SE" |
| K10 | Friedman test of a common seed effect, on the ranks of per-seed **Sharpe** (seeds as treatments, agents as blocks, χ² with 4 df, no ties) | p = 0.019896 (A), 0.062107 (B), 0.259755 (C). On per-seed annual-return ranks: 0.021302 / 0.085890 / 0.275205 | Sharpe ranks: `prereg-observations/spec_checks.out`, block "Friedman test", and the private notes; both rankings: `registration_checks.out`, block C1 |
| K11 | DSR of DDPG's 1.38, normal returns, 504 sessions | V = 1/T: 0.97 (N = 1), 0.92 (2), 0.78 (5), 0.65 (10); V = seed dispersion (sd 0.19 a year): above 0.90 up to N = 50 | private notes |
| K12 | Approximate DSR values worked out by hand while the specification was drafted, not by A0 code | with V from DDPG's four once-trained session Sharpes (sd ≈ 0.09 a year): about 0.97 at N = 4; with V from all 20 valid once-trained results (sd ≈ 0.33): about 0.85 at N = 21 | hand arithmetic (private notes); replaced by A0.6 |
| K13 | Alpha conversions | R0 SAC B linear 7.54% = 7.83% compounded; v1 0.22 → 0.199 linear, 0.18 → 0.166, 0.15 → 0.140, 0.20 → 0.182, −0.03 → −0.030 | private notes |
| K14 | Table traces | 71 of 72 Table 4 cells and 63 of 63 Table 3 cells equal stored outputs; DDPG (retrained) MDD stored −27.696%, printed −33.52%; seven distinct stored blobs hold that block (§5.2) | `2c4428f:rl_portfolio_trading_phase2.ipynb` cell 42; `e2c342b:LSTM_prediction.ipynb` cell 48; private notes; the seven blobs in `registration_checks.out`, block C5 |
| K15 | Run history | DDPG once-trained 43.3536% (`c31b3c8`), 45.7158% (`7d56c53`), 38.528% (`ea8ef30`), 55.512% (`848a611`); `buffer_size` 100000 → 10000 between `3b608ce` and `848a611`; one-pass DDPG 38.394% (Sharpe 1.36), a tear sheet that follows the two `total_timesteps=1` cells [INFERENCE: its attribution to those fits rests on execution order] | blobs of §5.2; `0384ee7:rl_portfolio_trading_phase2.ipynb` cells 33–34 and 44 (`registration_checks.out`, block C8); `prereg-observations/run_inventory.tsv` |
| K16 | Session Sharpe ratios of the once-trained DDPG test-window results | 1.380355 (S1), 1.487889 (S2), 1.27 (S4, two decimals), 1.384265 (S6). The reported DDPG Sharpe is not the highest of the four; its annual return is | blobs `4ceeeb0ce1…`, `a2225420a5…`, `f52470959a…`, `4c6c974f39…` (§5.2) |
| K17 | Reference points, all before costs | SPY 24.4922% a year, cumulative 55.118%, Sharpe 0.997196, MDD −33.7173%; 1/N 65.33% cumulative (28.52% a year); 100 shares of each 91.26% (38.21% a year) | `848a611:rl_portfolio_trading.ipynb` cell 52 (`registration_checks.out`, block C7); private notes |
| K18 | Minimum track record length, normal returns, one-sided 95% | against SR* = 0: DDPG 1.43 years, TD3 1.45, SAC 1.54, PPO 2.29, A2C 4.03. Against a fixed SR* = 1.1049: DDPG 35.89 years, TD3 38.65, SAC 53.59; undefined for PPO and A2C | `a0_planning.out`, block "P4 MinTRL" |
| K19 | One-sided predictive p of each printed level value, p = P(T₄ ≥ (x − mean)/(sd·√1.2)); "above" iff p < 0.025 | B: no cell above; smallest p 0.0263 (DDPG annual return), then 0.0869 (DDPG Sharpe). A: two cells above (DDPG annual return 0.0043, SAC annual return 0.0035); Holm over A's 15 cells leaves none below 0.05 (0.0597, 0.0518). C: seven cells above; Holm over C's 15 leaves two below 0.05 (DDPG annual return 0.0196, PPO −MDD 0.0411). Under exchangeable seeds, 0.375 "above" readings per setup are expected by chance (15 × 0.025) | `spec_checks.out`, block "one-sided predictive p" |
| K20 | Drawdown readings of v1's five trained-once drawdowns | A: A2C, PPO, DDPG, TD3 below (deeper); SAC inside. B: all five inside; half-widths 5.53 (A2C), 8.48 (PPO), 6.06 (DDPG), 10.22 (TD3), 13.50 (SAC) pp. C: A2C below, **PPO above** (v1 −25.33% against −28.06 ± 0.47%), DDPG, TD3 and SAC inside | `spec_checks.out`, blocks "one-sided predictive p" and "drawdown PI half-widths in setup B" |
| K21 | A0.9 readings by §8.2, Welch with Welch–Satterthwaite df, Holm within each claim × metric × setup | "DDPG highest annual return": ? in A, B and C (in C, A2C and PPO exceed DDPG, two-sided p 0.0202 and 0.0310, Holm 0.0808 and 0.0931). "DDPG highest Sharpe": ? in A and B; **✗ in C** (A2C against DDPG, t −4.30, df 4.0, Holm-adjusted two-sided p 0.0492). "TD3 and SAC better balance": ? in A, B and C; per agent A TD3 ?, SAC ◐; B TD3 ?, SAC ◐; C TD3 ◐ (t +0.00, equal means at four decimals), SAC ? | `spec_checks.out`, block "A0.9 comparative readings" |
| K22 | DSR break-even N (first N with DSR < 0.95) for 1.384265, normal moments, T = 504 | Var-1 = 1/T: 2. Unfloored: Var-2 (R0 B DDPG seeds, sd 0.1752 a year; 0.061 × 1/T) 6; Var-3 (DDPG's four sessions, sd 0.0890; 0.016 × 1/T) 85; Var-4 (all 20 once-trained results, sd 0.3340; 0.223 × 1/T) 3. With the board's floor max(V, 1/T), all four give 2 | `prereg-observations/dsr_floor.out` |
| K23 | C-94 against the 95% interval of a difference of two independent single runs, ±t₀.₉₇₅,₄ · sd · √2 = ±3.926 sd | B: all five inside (half-widths 25.40, 31.11, 32.74, 48.17, 27.50 pp for A2C, PPO, DDPG, TD3, SAC). A: four inside; DDPG's −25.69 outside ±23.00. C: three inside; A2C (±1.61) and DDPG (±21.12) outside | `spec_checks.out`, block "C-94" |
| K24 | C-93 at the planning SEs of §9 | MDE₈₀ exceeds v1's implied edge for DDPG, TD3 and SAC in all three setups. The registered SE would have to fall 24% (DDPG C) to 74% (SAC A) below planning to change one comparison | `spec_checks.out`, block "C-93 rule at the planning SEs" |
| K25 | Estimands: Sharpe of the seed-averaged series minus the mean of per-seed Sharpe | A +0.047 to +0.097; B +0.028 to +0.095; C +0.0002 to +0.019. The seed-averaged series is the more favourable estimand for the agents | `spec_checks.out`, block "estimands" |
| K26 | v1's annual returns at R0's A/B exponent 252/504 instead of pyfolio's 252/505 | A2C 20.51%, PPO 27.95%, DDPG 55.65% (stored cumulative 1.422632 gives 55.648%), TD3 42.10%, SAC 39.04%. No B reading changes; DDPG stays inside B's upper bound of 55.974% | `spec_checks.out`, block "annualisation exponent" |
| K27 | C-61 arithmetic | The 12 rows' rounding intervals for the benchmark mean μ_b intersect only under the compounded reading ([0.2480, 0.2524]). At point values, the 12 rows' μ_b have sd 0.0035 compounded against 0.0093 linear. Cell 52's stored SPY statistics (annual 0.244922, Sharpe 0.997196) give μ_b = 0.2508 by the same relation, inside the compounded interval | private notes; `spec_checks.out`, block "C-61 arithmetic" |

Var-1 to Var-4 name the four variance inputs of §7.4.

### 3.2 Predictions (not yet computed by anyone)

| # | Prediction | Reasoning | Confidence |
| --- | --- | --- | --- |
| U1 | No cell of F-1N (15 one-sided tests of the seed-averaged DRL series against 1/N, §7.2) is rejected by Holm at 0.05 under the primary test | The smallest known p is 0.133 at block 8 and 0.065 at block 63 (K7), against Holm's first bar of 0.05/15 = 0.003333. A non-studentised bootstrap gains no accuracy over asymptotics (Ledoit and Wolf 2008, Remark 3.3), which gives no reason to expect smaller p from studentising [INFERENCE] | high |
| U2 | No cell of F-1N has an unadjusted primary p < 0.05 | SAC B is the extreme cell and stays at or above 0.065 over every block tried (K7); the Jobson–Korkie test gives 0.1508 (K8) | moderate (the block-63 value shows sensitivity) |
| U3 | The automatic block lengths of the 16 linearised difference series (F-1N's 15 and the LSTM's) have a median between 2 and 20, and at least one exceeds 20 in setup A | The linearised Sharpe difference includes squared returns, which carry the 2020 volatility clustering [INFERENCE]. In A the turbulence rule's cash spells make the difference series persistent in March 2020 [INFERENCE] | low |
| U4 | The delta-method HAC z-test (5 and 29 lags) and the Jobson–Korkie test agree with the primary test on the sign of Δ in all 16 series, and none gives a one-sided p < 0.05 | Same reasons as U1. Correlation with 1/N is at least 0.95 in B and C (K9's source), so the difference statistic is close to normal [INFERENCE] | moderate |
| U5 | None of the 80 per-run tests (75 DRL runs and 5 LSTM runs against their setup's 1/N, B = 20,000) gives p < 0.05, under either the primary test or R0's test | The smallest of 50 per-run p at B = 2,000 was 0.1139. C was not computed per run, and its seed-averaged Δ is negative for every agent | high |
| U6 | The minimum track record of the excess series (agent minus 1/N) is defined for at most three of the 16 series, all in B. Where defined, it exceeds the 2.0-year window, except possibly SAC in B | A's agent seed means (15.99–25.10%) are below 1/N's 29.66%, and C's Δ is negative throughout. In B only SAC (38.52%) and DDPG (30.62%) have seed means above 1/N [INFERENCE: seed means, not the seed-averaged series] | moderate |
| U7 | The studentised primary p differs from R0's unstudentised p (block 8, B = 2,000) by less than 0.10 in at least 12 of the 16 series | Both target the same Δ. The differences seen across blocks for SAC B (0.150 → 0.065) set the scale [INFERENCE] | low |
| U8 | The A0 code reproduces every K item, at the stated decimals, from the committed inputs alone | They were computed from the same inputs, partly by independent scripts | high |

## 4. Units compared, and what is held fixed

A0 has no treatment arms. It compares fixed records.

| Unit | Content | Source |
| --- | --- | --- |
| U-v1 | v1's printed values: Tables 3 and 4 and the text | `main.tex:63, 227–247, 315–331, 338–352` |
| U-2021 | the authors' stored 2021 outputs: tear sheets, printed configurations, state prints, the SPY baseline | git objects of §5.2 |
| U-A | R0 setup A (`share-rule`): share env, turbulence rule, 5 agents × seeds 0–4 | `[S]`, `[E]` (§5.1) |
| U-B | R0 setup B (`share-no-rule`): the same with the rule off; the same 25 trained policies as A, trained twice deterministically | `[S]`, `[E]` |
| U-C | R0 setup C (`benchmark`): the `paper-2021` benchmark task, 5 agents × seeds 0–4, and the LSTM forecast × 5 | `[B]` |
| U-1N | 1/N buy-and-hold of the 20 stocks, per setup: A/B `equal_weight_buy_and_hold` in `[E]` (with 0.1% fees); C `equal-weight-buy-hold.json` | as stated |

**Held fixed.**

- **Inputs.** Pinned by the hashes of §5; the A0 code refuses to run on a mismatch.
- **Window.** 2019-01-02 to 2020-12-31: 505 account values and 504 returns in A
  and B; 506 values from 2018-12-31 and 505 returns in C.
- **Metric definitions.** Those of `rl/bench/scoring.py` and
  `rl/trade/metrics.py` (§6), at the `main` commit that holds the A0 code.
- **Seed-averaged series.** The mean of the daily returns over seeds
  (`reports/r0-wang-zhang-2026/evidence/analyze.py:127`), as R0 defined it.
- **No new data, no new runs, no change to R0's files.**
  `reports/r0-wang-zhang-2026/claims.json` and `preregistration.md` are not
  edited. `tests/test_bench_verdicts.py:231–242` pins R0's claim ids.
- **A and B are one set of policies.** They are reported as two readings of the
  same 25 policies, never pooled as ten seeds.

**Headline setup.** B, the closest of R0's setups to the notebook behind
Table 4. A and C are printed beside it. R0 made A primary. The choice of B was
made knowing K3, and B is the setup least favourable to a ✗ on 55.51% (§14).

## 5. Data and hashes

Nothing is downloaded. Every input is a committed file or a git object.

### 5.1 Committed files (sha256 at `e965b20`, `shasum -a 256`)

| File | Role | sha256 |
| --- | --- | --- |
| `reports/r0-wang-zhang-2026/evidence/paper-2021-share-env-equity.json` | `[E]`: 50 runs × 505 daily account values, and 1/N | `8cead338090fce0563770a7970c0fffdaf8d6d063f6398be3e58c0226cdcb4be` |
| `reports/r0-wang-zhang-2026/evidence/paper-2021-share-env.json` | `[S]`: per-run Sharpe, annual return, MDD (4 decimals), command, data hash | `1403112d6e70e7bd2428af42aaeec18763ffbffa42a180ceff46f68471e687cc` |
| `reports/r0-wang-zhang-2026/evidence/summary.json` | R0's summary (K items) | `f568238a0e902a1a70289a02dcab26b8ab63aaf926b3899626ec6e23b7ab627a` |
| `reports/r0-wang-zhang-2026/evidence/analyze.py` | R0's analysis (Step 1 gate) | `b60113d5394932f2bb5afd2f6a6f45953b18e7f5c402b9ada07136d6cb923d1b` |
| `reports/r0-wang-zhang-2026/evidence/tables.md` | regenerated by Step 1 | `18083aa29dad237312ad6ff0c9c9a61dfdcdac70f5b45d676245a9c1de7bd305` |
| `reports/r0-wang-zhang-2026/claims.json` | regenerated by Step 1; read only | `c9d5544a6175f16c66085ec14e1d138eb31eb32d054cc4e51c04b5a52a13e8fa` |
| `leaderboard/historical/paper-2021/a2c.json` | `[B]`: setup C per-seed equity (506 points) and turnover | `a68f3f6cde35a92ee84da72f96a9724cdba48d60c3d89117f93155cf190814d0` |
| `leaderboard/historical/paper-2021/ppo.json` | as above | `7eb1965d03ba6bbe2b6c416ea85647a58c84eaef29b03ebed65efdfcbd0e7831` |
| `leaderboard/historical/paper-2021/ddpg.json` | as above | `1ad4ca7d22abd69f16e72514472106292242c1f695eae2358ecee34d65464d4c` |
| `leaderboard/historical/paper-2021/td3.json` | as above | `84905041d829c91c236e2c64c12ea563c96a6f40259c49856a1e95ac5a5744e2` |
| `leaderboard/historical/paper-2021/sac.json` | as above | `6a731edf3ff9d1be749550d1fec2a500ca852723e2cc4d1b51b87fbd1eed1642` |
| `leaderboard/historical/paper-2021/lstm-forecast.json` | `[B]` LSTM | `d56aaf04bb2225df6f9e981cbfc5a8312248adab2c3ea1dc9e39b6deeafaed50` |
| `leaderboard/historical/paper-2021/equal-weight-buy-hold.json` | C's 1/N | `48cfb794ed4202d96b14285d036c719924713aaf526e46c0b798dde2d4ff8a33` |

Every hash was recomputed on 2026-11-23, and again on 2026-11-29 at `38b434e`,
and matches. No file of this table changed between `e965b20` and `38b434e`.

### 5.2 Git objects (2021 history, read with `git cat-file blob <id>`)

Cell numbers are 0-based positions in the notebook's `cells` list.

| Commit:path | Blob id | Used for |
| --- | --- | --- |
| `848a611:rl_portfolio_trading.ipynb` | `4c6c974f39afec9f0bc87e99d4b265f41bd7a425` | Table 4 trained-once rows (cell 51 stream; TD3 and SAC tear sheets cells 61–62), printed configurations (cells 36, 39, 42), anchors (cell 48), SPY (cell 52) |
| `2c4428f:rl_portfolio_trading.ipynb` | `553e10b21b175e3187d5d9009f0fe6126fe6a54b` | final copy of the same session: cell 51 (the text stream with six-decimal evaluation values of all five agents, including TD3's Sharpe 1.368851 and SAC's 1.326743) and tear sheets cells 55–59 |
| `2c4428f:rl_portfolio_trading_phase2.ipynb` | `c67eb161ba23019b7dbd46f27d0e39f593f5a2cb` | final retrained rows (cells 40–44) |
| `2808b3b:rl_portfolio_trading_phase2.ipynb` | `a6330db2dd4636d1af4010c3bc38639ee5fa211a` | A2C and PPO retrained (cells 42–43) |
| `dbc9354:rl_portfolio_trading_phase2.ipynb` | `9bec32e15e02bd5f927baaa6c60422e104fe078e` | DDPG, TD3 and SAC retrained (cells 44–46), including the stored −27.696% |
| `e2c342b:LSTM_prediction.ipynb` | `81d8c547fb63102d45b52f962d0c8926413185ce` | Table 3 (`ret_df`, cell 48); LSTM rows (cells 69–70) |
| `0384ee7:rl_portfolio_trading_phase2.ipynb` | `9e0d2bd40d241671be75fe8d3260c2d2957194d6` | one-pass DDPG: code cells 33–34 (`total_timesteps=1`), tear sheets cells 44 (DDPG 38.394%, Sharpe 1.36) and 45 (TD3 18.982%); the tear sheets are attributed to the one-pass fits by execution order |
| `aff8a54:FinRL_stock_trading_NeurIPS_2018.ipynb` | `c9b7a96be31e1a031927a1a7189e99089b1a429e` | the 80-step SAC trial: `total_timesteps=80` (cell 55), prediction (cell 65), tear sheet (cell 74: annual return 13.606%, Sharpe 0.65, MDD −32.546%) |
| `c31b3c8:rl_portfolio_trading.ipynb` | `4ceeeb0ce1af2dd1f356324952e4a3f0b560a377` | session S1 |
| `7d56c53:rl_portfolio_trading.ipynb` | `a2225420a5d84a0e4ab718f8b48cf844bfe9fbd0` | session S2 |
| `6ce8688:rl_portfolio_trading.ipynb` | `fb871babec9025e44f9e32ca8d239870820d1594` | session S3 (A2C 0.932570 and PPO 0.782907, cell 43): two of Var-4's 20 values |
| `ea8ef30:rl_portfolio_trading.ipynb` | `f52470959a0a03c5ba22eafaa37b1f8513a24f91` | session S4 |
| `3b608ce:rl_portfolio_trading.ipynb` | `fb88f3ca993a6b64e69a4d1e51273a7bafaafe52` | session S5 |
| `5398214:rl_portfolio_trading_phase2.ipynb` | `379fe443bcf93bd217435ab4de0f74abe73322c4` | rolling session RS1 |
| `8746de5:rl_portfolio_trading_phase2.ipynb` | `8d4ed6317ec493a57b2edef9f07c83dc45dccba6` | rolling RS2 |
| `ff600b1:rl_portfolio_trading_phase2.ipynb` | `96626cf171380721095b9c9cc1427cfc161c8732` | rolling RS3 |
| `cb01533:rl_portfolio_trading_phase2.ipynb` | `aa147e37b4ef680706cac11d292fc7772730ac83` | rolling RS4 |
| `ea8ef30:rl_portfolio_trading_phase2.ipynb` | `92749c7fadec62d9a4d31302f9d031b486eeec68` | rolling RS5 (the inventory names `afe8a43 / ea8ef30`; the blob used is `ea8ef30`'s, and `afe8a43`'s is `203138fc5191e70027093c2ab493485548e87d02`) |
| `b4fab52:rl_portfolio_trading_phase2.ipynb` | `40bd6c5a62d3044f1a880051c77d3a1d195e2fd9` | rolling RS6 |
| `53c716b:rl_portfolio_trading_phase2.ipynb`, `952461c:rl_portfolio_trading_phase2.ipynb` | `d2f4ed3ff05e5feeeb4531176f94c5c1ae8df6a1`, `6a9a0e122cbc436bdee380a663b5e90cfbb94429` | two of the seven stored DDPG (retrained) blocks |
| `2c4428f:README.md` | `a68965002faa01dc6de7503995ef5539e7f830fa` | the 2021 README line |

Rolling RS7 to RS9 are the `0384ee7`, `dbc9354` and `2808b3b` rows above.
RS1 to RS9 are the run inventory's rows of the same names (§5.4). Every
commit in this table is an ancestor of `main` (`git merge-base --is-ancestor`),
so a full clone holds them. The repository is not shallow. Git blob ids are
SHA-1 content hashes, and every id above, with the scan rule's seven blobs
below, was re-checked with `git rev-parse` on 2026-11-23 and again on
2026-11-29. The A0 manifest also
records the sha256 of each blob's bytes. `2c4428f` is dated 2021-06-08
12:09:19 −0700. The notebooks left `main` in `0feaad7` (2026-10-13).

**Scan rule for "every stored DDPG (retrained) block" (C-70).** Scan every
distinct blob, reachable from `main`, of two paths:
`rl_portfolio_trading_phase2.ipynb` and
`.ipynb_checkpoints/rl_portfolio_trading_phase2-checkpoint.ipynb`, in the
history of the code commit (`git log <commit> -- <path>`, then
`git rev-parse <commit>:<path>`). Collect each blob's pyfolio performance
blocks whose annual return is printed as 29.823% (tear sheet) or 0.29823
(text stream), and count once per distinct blob. Seven such blobs are known,
all with −27.696% (`registration_checks.out`, block C5):

- five of the notebook path: `9bec32e15e…` (`dbc9354`), `a6330db2dd…`
  (`2808b3b`), `c67eb161ba…` (first at `5a199eb`; it is also `2c4428f`'s),
  `d2f4ed3ff0…` (`53c716b`) and `6a9a0e122c…` (`952461c`);
- two only in the checkpoint path: `9279041ff12b7177c7c640ae4d53d80df46196c8`
  (`dbc9354`) and `4ceee79d6ae46ac47a7effcd898f107ecc0091cc` (`2d6496a`).

A scan of the notebook path alone finds five, not seven. The count and the
blob list are K14 items that the code must reproduce.

### 5.3 v1's text

v1's values are transcribed once into `v1_cells.json` (§10.2), each cell with
its `main.tex` line, the printed string and the parsed value. The
transcription is checked against arXiv's source for 2609.31870v1: eprint
sha256 `639f654537d0e16951229e6cbea55e6826e9e1866661015e85bf44b8f26ef5d2`,
`main.tex` sha256
`30995e9c7d0c835037c335ba3558b82f505002da6d1b5e4e87373c19b5475bb3`. Neither
file is committed by A0 (§16, D10). The check is run once by
`check_v1_cells.py` and its output is committed with the code
([CHECK:v1-cells]).

### 5.4 Observations committed with this file (`reports/r7-wang-zhang-retest/prereg-observations/`)

These are the planning computations and checks made before this file. They
are observations, not A0 code. Without them, the K items and planning values
rest on files outside the repository. R1
(`reports/r1-finrl-ensemble/preregistration.md:126–127`) and R2
(`reports/r2-tradingagents-replication/prereg-observations/mde.py`) did the
same.

| File | What | sha256 |
| --- | --- | --- |
| `a0_planning.py` | precision and power planning values from R0's committed per-seed records; timing prototypes on synthetic returns. Arguments: the repository root and the run inventory | `56be2817e132545760ecfede576047b0492b2ce697b4f4b38c228505489539cf` |
| `a0_planning.out` | its output | `f272489b3b24c38d0a0c84660a9bd5fcdacea84c1736b4b1578cf1857af4bcc8` |
| `session_sharpes.py` | reads stored 2021 tear-sheet text from git objects | `560c4d310624dbb50618be021c2f53b977c26442262758b450759ec20ad70660` |
| `session_sharpes.out` | its output | `e00f253f9efddde40762b1080397dfa3db58b1be7dd8f063e5c69ac879ef51c2` |
| `spec_checks.py` | checks on `summary.json` and on v1's printed Table 4 made before this file; uses SciPy | `444a3f8ae5d2acdf8ce30852f7bbeeb53dbca4b77e1b8489a03bbb4f8b6b2bc9` |
| `spec_checks.out` | its output | `0cdfbb9af9e06123591fed644791e2419040c6245c954bd72e5b50e34e5ada2f` |
| `dsr_floor.py` | deflated-Sharpe grids under Var-1 to Var-4 from stored 2021 scalars | `24fd1958b1fd9b2d7c7bab9c593040942bc89a3ab03e4786a8fdaab126dc8cca` |
| `dsr_floor.out` | its output | `c9ecb6b428b1569954c1b893c30029834d47d0eb50a8eb2c97e150bfc0f2e7f3` |
| `run_inventory.tsv` | the 2021 run inventory: a derivative of the blobs of §5.2, made by hand from their stored outputs; `a0_planning.py` block P5 reads it | `6cc0d7029840c84125e92c1ecb8a8009373c655f4bcacd78d08e778a5829db3b` |
| `registration_checks.py` | the checks made on this file (2026-11-23): Friedman on both rankings, the best seed per agent in A, Jobson–Korkie and R0's test for SAC B, the scan rule of §5.2, the six-decimal stored values, SPY's 2021 statistics, the README line, the one-pass cells, the 80-step SAC trial. Argument: the repository root; uses numpy and `rl.bench.scoring`; no output line depends on timing | `2f1a5e6512884c4ba6ef1615b911aab945cf8c9fd0ba2fa5f02cfe60cd5d906f` |
| `registration_checks.out` | its output | `6ceb250d3c4a7c2556ec0095b2cedc7e6ec4ae810b15526d3a80691d181bea3e` |
| `README.md` | states the above; that `spec_checks.py` uses SciPy, which the lock does not pin; that `run_inventory.tsv` is a labelled derivative, not a record; the changes of 2026-11-29 described below; and the commands that regenerate each output | – |

The scripts were first run on 2026-11-22 and 2026-11-23. On 2026-11-29,
before this file merged, their comments, their printed labels and the
inventory's provenance column were edited to remove working labels and
references to the private notes; the rolling sessions are named RS1 to RS9,
as in §5.2. The last five blocks of `spec_checks.py`, whose values had first
been computed by separate commands, were added to the script. Every output
was then regenerated from the repository root. Apart from labels, block
headings and the wall times of `a0_planning.out` (§12), every printed value
equals the first computation, so no K item and no planning value of §9
changed. The
hashes above are those of the committed files. The A0 code does not read any
of these files. It rebuilds the session history from the blobs (§10.2).

### 5.5 Known defects of the inputs

- **R0's records lack provenance.** `[S]` and `[E]` record no commit, versions
  or timestamp. The `[B]` records cite `68c03c7`, which lacks `rl/bench`, and
  were created 06:55:27–07:53:51 UTC on 2026-10-13 (their `created` fields),
  before any commit holding that code. A0 reads them as given and says so.
- **R0's price file** (sha256 `1d6537…544f`, 105,680 rows) is not on disk. A0
  needs only the committed account values.
- **`[S]` rounds to four decimals.** The curves in `[E]` reproduce `[S]` to
  4.99e-5. A0 uses `summary.json`'s per-seed values for the seed statistics,
  as R0 did, so that K items reproduce. It uses the curves for every
  time-series statistic.
- **Seeds may not be exchangeable.** Seed 0 is the best seed for every agent in
  A, in Sharpe and in annual return (`registration_checks.out`, block C2;
  K10). No mechanism is known.
- **The 2021 tear sheets print NaN for skew and kurtosis** in every block
  checked: `848a611` cell 51, all three agents' evaluation blocks, and the SPY
  block of cell 52. A0.6 therefore cannot use v1's own higher moments.
- **Some 2021 session values were printed to two decimals** (S4 DDPG Sharpe
  1.27; S5 A2C and PPO 1.01). S5's DDPG, TD3 and SAC tear sheets are an
  identical artefact (31.534%) and are excluded.
- **`ea8ef30`'s DDPG configuration is ambiguous.** The source says buffer 100000
  and learning rate 0.0005; the printed kwargs say 50000 and 0.001. A0 reports
  the printed values.
- **The 2021 notebooks were not run top to bottom.** Execution counts are out of
  order and a hidden global is used. Stored outputs are evidence of what was
  printed, not a recipe.
- **The rendered 2021 tear sheets are HTML tables.** A0 parses the blobs itself.

### 5.6 Not available

- Daily account values of any 2021 run (`git log --all -- 'results/*'
  '*account_value*'` returns nothing). v1's daily returns therefore enter no
  bootstrap; v1's numbers enter A0 only as printed or stored summary values.
- A daily SPY or `^GSPC` series. Only SPY's 2021 summary statistics are stored
  (cell 52).
- R0's run directories and the code commit of setups A and B.
- The CS230 report. It is not in the repository (§16, D9).
- The 80-step SAC trial's unrounded Sharpe ratio. Its tear sheet prints 0.65
  to two decimals (§5.2). The trial counts in N = 21 (§7.4); it is not one of
  Var-4's 20 values, which are the main notebook's sessions, as K22 was
  computed.

## 6. Metrics

- **Returns.** Daily simple returns from account values, r_t = V_t/V_{t−1} − 1.
- **Annual return.** (V_T/V_0)^(252/n) − 1 for n returns (`rl/trade/metrics.py:33`, through `rl/bench/scoring.py:136`).
- **Sharpe.** √252 · mean(r)/std(r, ddof 1), risk-free rate 0 (`scoring.py:81–90, 138`).
- **Maximum drawdown.** Largest peak-to-trough fall, including the starting value (`scoring.py:140`).
- **Orientation.** Every level cell is oriented so that larger is better:
  drawdown enters as −depth, so v1's −33.52% is the value −0.3352. "Above the
  interval" then means v1's value is better than R0's seeds support.
- **Kurtosis.** PSR, DSR and the minimum track record use non-excess kurtosis
  γ₄ (3 for a normal), as `scoring.py:184` does. `rl/trade/metrics.py:136`
  returns excess kurtosis and is never passed into those formulas.
- **v1's values.** Printed values for readings, stored unrounded values for
  computations (§2). v1's annualisation is pyfolio's: 252/505, with 505 values
  including the leading NaN. Reference points use the same exponent (K17).
- **Common exponent.** R0's A and B annual returns use 252/504 over the same
  504 returns (`rl/trade/metrics.py:39`), so v1's annual return is 0.04–0.14 pp
  below what R0's definition gives for the same path (K26). Each annual-return
  reading in A and B is therefore also printed with v1's printed cumulative
  return re-annualised at 252/504, and both readings are reported if they
  differ. C's window starts on 2018-12-31, one session before v1's, so its
  annual-return cells compare slightly different windows; the text says so.

## 7. Planned analyses

### 7.1 Seed-level statistics (training noise; the unit is the seed)

Per agent, setup and metric (annual return, Sharpe, −MDD), from
`summary.json` `per_setup.<setup>.<agent>.<metric>.values`:

- **Mean and interval.** Mean, sd (ddof 1), and the 95% t interval of the mean
  with exact quantiles (t₀.₉₇₅,₄ = 2.7764451052; t₀.₉₇₅,₃ = 3.1824463053).
  R0's three-decimal table (`analyze.py:59`) is used only to reproduce K items.
- **Prediction interval (PI).** mean ± t₀.₉₇₅,ₙ₋₁ · sd · √(1 + 1/n), the
  interval of the level-cell rule (§8.1). At n = 5 the half-width is 3.0414
  sd; at n = 4 it is 3.5581 sd.
- **Log-scale PI** (descriptive). For annual return, the same interval computed
  on ln(1 + g) per seed and transformed back; for drawdown, on ln(1 − depth).
  It decides nothing [INFERENCE: choice settled here].
- **Rank.** k is the number of seeds ≥ v1's value, and the rank p is
  (k + 1)/(n + 1). Its floor at n = 5 is 1/6 = 0.1667.
- **Predictive p.** p = P(T_{n−1} ≥ (x − mean)/(sd · √(1 + 1/n))), one-sided
  in the favourable direction, and its Holm adjustment over these 15
  upper-tail p-values of the setup. "Above the PI" is the event p < 0.025;
  "below the PI" is the mirror event in the lower tail, which is not
  Holm-adjusted.
- **Leave-one-out.** All of the above with each seed left out (n = 4), for the
  PI reading and for the lab-rule symbol.
- **Lab-rule symbol.** The logic of `analyze.py:234–243` (`judge`) applied to
  the oriented values, with R0's `_T975` table and, as p, R0's own
  `p_value` for that agent and setup from `summary.json`. It must reproduce K5
  and K6.
- **Friedman test.** A common seed effect across the five agents in each
  setup: ranks of per-seed **Sharpe** within each agent (agents as blocks,
  seeds as treatments, average ranks on ties), χ² = 12/(b·k·(k + 1)) · ΣR_j² −
  3b(k + 1) with b = k = 5, p = exp(−x/2)(1 + x/2) (χ² with 4 df). The
  annual-return ranks are printed beside it. Descriptive, and chosen after the
  pattern was seen. A and B are one set of policies, so their two tests are not
  two pieces of evidence.

### 7.2 Time-level statistics (market noise; the unit is the trading day)

**Primary test: family F-1N.** For each of the 15 seed-averaged DRL series (5
agents × A, B, C) against its setup's 1/N, H1: Sharpe(agent) > Sharpe(1/N).
R0's LSTM in C is tested the same way but sits outside the family: A0
addresses no LSTM row, and R0's LSTM is a different strategy.

**Estimand.** The seed-averaged series is a five-policy equal-weight ensemble.
Its Sharpe exceeds the mean per-seed Sharpe by up to 0.097 (K25), no single
trained agent delivers it, and v1's values are single runs. F-1N keeps it as
primary, as R0 and the lab's rule (`.plan/lab-protocol.md:90`) define it. The
per-seed estimand is a required second column (below and §8.1). The text names
the estimand of every number it quotes.

**Studentised circular block bootstrap**, after Ledoit and Wolf (2008), defined
in full here so that the result does not depend on a reading of that paper:

- Let a_t and b_t be the agent's and 1/N's daily returns, t = 1…T, and
  y_t = (a_t, b_t, a_t², b_t²). Let ȳ be the mean over all T rows.
- Δ_m = f(ȳ) = μ_a/√(γ_a − μ_a²) − μ_b/√(γ_b − μ_b²), per period, with
  (μ_a, μ_b, γ_a, γ_b) = ȳ (moment form, ddof 0).
- ∇f = (γ_a/v_a^{3/2}, −γ_b/v_b^{3/2}, −μ_a/(2v_a^{3/2}), μ_b/(2v_b^{3/2})),
  with v = γ − μ², evaluated at ȳ.
- Ψ̂ is the block-mean estimator: with l = ⌊T/b⌋ non-overlapping blocks of
  length b starting at t = 1, ζ_j = √b · (mean of y over block j − ȳ), and
  Ψ̂ = (1/l) Σ_j ζ_j ζ_j′. The last T mod b rows do not enter Ψ̂.
- se = √(∇f′ Ψ̂ ∇f / T); t_obs = Δ_m / se.
- **Resamples.** For each resample, ⌈T/b⌉ block starts uniform on {0, …, T − 1};
  block i takes rows (s_i + j) mod T for j = 0…b − 1; the blocks are
  concatenated and truncated to T rows. All starts of one call are drawn by a
  single `rng.integers(0, T, size=(B, ⌈T/b⌉))` on a fresh
  `numpy.random.default_rng(seed)`, so the draws do not depend on chunking.
- In each resample, Δ*_m, ∇f* (at ȳ*), Ψ̂* (the same estimator on the
  resample) and se* are recomputed, and t* = (Δ*_m − Δ_m)/se*. A resample
  whose se* is not finite and positive counts as t* = +∞.
- **p-value.** p = (1 + #{t* ≥ t_obs})/(B + 1), one-sided.
- **Point estimate.** The reported Δ is √252 · (Sharpe_a − Sharpe_b) with ddof
  1 (`scoring.py:81–85`).
- **Interval.** 95%: √252 · √((T − 1)/T) · (Δ_m ± q · se), where q is the 0.95
  quantile of |t*| (`numpy.quantile`, default linear method). The factor
  √((T − 1)/T) centres it on the ddof-1 point estimate [INFERENCE: choice
  settled here].

**Block length.** b = max(1, ⌊b̂ + 0.5⌋), with half rounding up (not Python's
half-to-even `round`). b̂ is the Politis–White automatic length for the
circular block bootstrap (Politis and White 2004) with the correction of
Patton, Politis and White (2009), computed on the linearised series
ψ_t = ∇f′(y_t − ȳ):

- R(k) is the sample autocovariance of ψ (divisor T, mean-centred) and ρ(k) =
  R(k)/R(0);
- c = 2, K_n = max(5, ⌈√(log₁₀ T)⌉), m_max = ⌈√T⌉ + K_n;
- m̂ is the smallest m in 0…m_max with |ρ(m + k)| < c√(log₁₀ T / T) for every
  k = 1…K_n; if none qualifies, m̂ = m_max [INFERENCE: choice settled here];
- M = min(2m̂, m_max); flat-top window λ(s) = 1 for |s| ≤ 1/2, 2(1 − |s|) for
  1/2 < |s| ≤ 1, 0 otherwise;
- Ĝ = Σ_{k=−M}^{M} λ(k/M)|k|R(k), ĝ(0) = Σ_{k=−M}^{M} λ(k/M)R(k), D_CB =
  (4/3)ĝ(0)²; if M = 0, Ĝ = 0;
- b̂ = (2Ĝ²/D_CB)^{1/3} T^{1/3}, capped at ⌈min(3√T, T/3)⌉.

**Resamples and generator seeds.** B = 20,000. Generator seed 0 is primary and
seed 1 is a stability run. If any Holm decision, or any unadjusted p, crosses
0.05 between seeds 0 and 1, both values are printed and the cell is labelled
"not resolved by the bootstrap". Such a cell counts as not rejected wherever
a rule of §8 asks for a rejection. No further seeds are drawn. At B = 20,000 the
Monte Carlo SE of a p at Holm's first bar (0.003333) is 0.00041, 12.2% of the
bar, against 39% at R0's 2,000 resamples.

**Multiplicity.** Holm at family-wise 0.05 over the 15 one-sided p-values
(Holm 1979). Holm is valid under any dependence, including the identity of A's
and B's policies. Per-setup Holm (5, 5 and 5 tests) is printed beside it as
secondary.

**StepM and SPA, conditional.** They are run, per setup, if any of the 15
unadjusted primary p-values is below 0.05 at generator seed 0 or at seed 1.
Otherwise they are not run, and the text states that no agent beats 1/N at 5%
under Holm, and that StepM and SPA_c were not run because no unadjusted p is
below 0.05; computed on one set of draws, neither can then reject, because the
bootstrap maximum over agents dominates any one agent's statistic
[INFERENCE]. The primary p-values use each series' own block and draws, so
this bound is approximate for them, and the text says so. When they run, they
are printed beside Holm; Holm stays the registered decision. Their
definitions are fixed now [INFERENCE: choices settled here]:

- **Joint draws.** Within a setup, the five series are resampled with one index
  set per resample, at the common block b_J = the median of the five automatic
  blocks, half rounding up, generator seed 0, B = 20,000. The observed t_k,
  se_k and the draws t*_k used by StepM and SPA_c are all computed at b_J.
- **StepM** (Romano and Wolf 2005). Order the observed t_(1) ≥ … ≥ t_(5). For
  j = 1…5, p̃_(j) = (1 + #{max_{i ≥ j} t*_(i) ≥ t_(j)})/(B + 1), with t* the
  centred studentised draws; the adjusted p is p_(j) = max_{i ≤ j} p̃_(i).
- **SPA_c** (Hansen 2005). T_SPA = max(max_k t_k, 0). Recentring μ̂_k = Δ_{m,k}
  if t_k ≤ −√(2 ln ln T), else 0. T* = max(max_k (Δ*_{m,k} − Δ_{m,k} +
  μ̂_k)/se_k, 0), with se_k from the original sample.
  p = (1 + #{T* ≥ T_SPA})/(B + 1).

**Secondary columns, outside any family, labelled descriptive:**

- **Block grid.** The same studentised test at b ∈ {1, 4, 8, 16, 32, 63}, with
  l = ⌊T/b⌋ printed beside each. Any column with l < 20 (at T = 504: b = 32,
  l = 15; b = 63, l = 8; and any automatic b above 25) is flagged "few blocks"
  in every table and never quoted alone.
- **R0's test.** `scoring.sharpe_difference` (unstudentised stationary
  bootstrap) at block 8, at the grid's other five blocks and at the automatic
  block b, B = 20,000, seed 0 (7 blocks).
- **Seed-mean estimand (required for ✅, §8.1).** The mean over the five seeds
  of per-seed Sharpe minus 1/N's Sharpe, each Sharpe as in §6 (√252, ddof 1,
  risk-free rate 0). Paired stationary bootstrap that draws
  one set of dates per resample for all five seeds and 1/N, as
  `reports/r1-finrl-ensemble/evidence/l2.py:248–264` does (`_stationary_indices`,
  mean block 8, chunks of 200 resamples, B = 20,000, `default_rng(0)`). The 95%
  interval is the 2.5th and 97.5th percentiles (`numpy.percentile`, linear).
  The one-sided p is centred as in `scoring.sharpe_difference`:
  p = (1 + #{d*_b − d ≥ d})/(B + 1). An edge means the interval's lower end is
  above 0.
- **Delta-method z-test.** se_HAC = √(∇f′ Ψ̂_HAC ∇f / T), with Ψ̂_HAC = Γ₀ +
  Σ_{k=1}^{L} (1 − k/(L + 1))(Γ_k + Γ_k′) and Γ_k = (1/T) Σ_t (y_t − ȳ)(y_{t−k}
  − ȳ)′. L = 5 (the rule ⌊4(T/100)^{2/9}⌋ of `scoring.py:98`) and L = ⌊1.3√T⌋ =
  29. z = Δ_m/se_HAC, p = 1 − Φ(z). This is a test of the form of Ledoit and
  Wolf's asymptotic test (2008, §3.1), with Bartlett weights, without
  prewhitening or their factor T/(T − 4), and one-sided (§15, deviation 8).
  It is not described as Opdyke's (2007) closed-form test: Ledoit and Wolf's
  Remark 3.1 says that Opdyke's formulae for time series are incorrect.
- **Jobson–Korkie with Memmel's correction.** The test of Jobson and Korkie
  (1981) as corrected by Memmel (2003): z = (SR_a − SR_b)/√(θ/T), θ =
  2 − 2ρ + ½(SR_a² + SR_b² − 2SR_a SR_b ρ²), with per-period Sharpe ratios at
  ddof 1 and ρ the Pearson correlation. One-sided p = 1 − Φ(z). θ is the
  delta-method variance from the covariance matrix for i.i.d. bivariate
  normal returns that Ledoit and Wolf (2008) §2 give for Memmel's test;
  neither original was read in full for this file.
- **Per-run tests.** Each of the 80 runs (75 DRL, 5 LSTM) against its setup's
  1/N: the primary test at the run's automatic block (generator seed 0) and
  R0's test at block 8, B = 20,000, seed 0. Counts of p < 0.05 and the smallest
  p are reported, with no family.
- **Autocorrelation.** Lag-1 to lag-5 sample autocorrelations (divisor T,
  mean-centred) of each seed-averaged series and of 1/N, and Lo's
  η(252) = 252/√(252 + 2 Σ_{k ≤ 5} (252 − k)ρ_k) (Lo 2002), with ρ_k = 0 beyond
  lag 5.

### 7.3 Power and track record (A0.5)

- **Paired SE.** The primary bootstrap's se on the scale of the reported Δ,
  √252 · √((T − 1)/T) · se, as in the interval of §7.2, and, for comparison,
  the sd of R0's unstudentised bootstrap draws.
- **MDE.** MDE₈₀ = (z₀.₉₅ + z₀.₈₀) · SE = 2.4865 · SE unadjusted, and
  3.5547 · SE at Holm's first bar for 15 tests.
- **Power.** Against v1's implied edge (v1's printed Sharpe minus the setup's
  1/N Sharpe, computed from the curves), Φ(edge/SE − z₀.₉₅) unadjusted and
  Φ(edge/SE − z_{1−0.05/15}) at Holm's first bar, the most favourable Holm
  step. Both are printed, because the registered decision is Holm's. The
  implied edge sets v1's single-run Sharpe, from the 2021 pipeline and prices,
  against R0's 1/N; v1's own daily 1/N series is not stored. It is a planning
  reference, not v1's estimand.
- **Minimum track record length** (Bailey and López de Prado 2012):
  1 + [1 − γ₃ SR + (γ₄ − 1)/4 · SR²] · (z₀.₉₅/(SR − SR*))², with per-period SR
  and non-excess γ₄, in sessions and in years (sessions/252); undefined when
  SR ≤ SR*. Computed for (a) the excess series e_t = r_agent − r_1/N of every
  F-1N cell against SR* = 0, with sample moments (skew and kurtosis from
  ddof-0 standardised values, as `scoring.probabilistic_sharpe`); and (b) v1's
  five printed Sharpe ratios against SR* = 0 and against SR* = 1/N's Sharpe in
  B (1.1049) and SPY's stored 0.997196, each under normal moments and under the
  moments of the same agent's seed-averaged series in A, B and C. These ignore
  the correlation with the benchmark, because v1's daily returns are not
  stored; the text says so.

### 7.4 Deflated Sharpe (A0.6)

DSR as in `scoring.py:168–216` (Bailey and López de Prado 2014), evaluated from
moments: PSR(SR₀) = Φ((SR − SR₀)√(T − 1)/√(1 − γ₃SR + (γ₄ − 1)/4 · SR²)), and
SR₀ = √V · [(1 − γ)Φ⁻¹(1 − 1/N) + γΦ⁻¹(1 − 1/(N e))], γ the
Euler–Mascheroni constant; at N = 1, SR₀ = 0 (PSR against zero), as
`scoring.deflated_sharpe` does.

- **Inputs.** v1's five stored trained-once Sharpe ratios (0.821682, 1.094789,
  1.384265, 1.368851, 1.326743 for A2C, PPO, DDPG, TD3, SAC), read from the
  text stream of `2c4428f:rl_portfolio_trading.ipynb` cell 51; the first three
  are also in `848a611` cell 51, while `848a611`'s TD3 and SAC tear sheets
  (cells 61–62) print 1.37 and 1.33 (`registration_checks.out`, block C6).
  They are annualised and are converted to per period by dividing by √252.
  T = 504 [INFERENCE: pyfolio's Sharpe uses `nanmean` over the 504 non-NaN
  returns].
- **Moments.** Normal (γ₃ = 0, γ₄ = 3) as primary, because the 2021 skew and
  kurtosis are NaN (§5.5). Sensitivity: the sample moments of the same agent's
  seed-averaged series in setup B.
- **Variance of trial Sharpe ratios** (per period, sample variance with ddof 1,
  as `rl/bench/leaderboard.py:239–241`):
  - Var-1 = 1/T (the board's floor);
  - Var-2 = between-seed variance of per-period Sharpe in R0 B for the agent;
  - Var-3 = variance over the agent's valid once-trained 2021 session results
    on the window (DDPG: S1, S2, S4, S6; K16);
  - Var-4 = variance over all 20 valid once-trained agent-session results (S1
    5, S2 5, S3 2, S4 1, S5 2, S6 5).
- **Primary variance = max(V, 1/T)**, the board's definition
  (`rl/bench/leaderboard.py:242`). Var-2 to Var-4 lie below 1/T for DDPG (0.061,
  0.016 and 0.223 × 1/T; K22), so under that definition they collapse to Var-1.
  The unfloored Var-2 to Var-4 grids are printed as a labelled sensitivity. A
  cross-sectional variance below the sampling floor means the trials share one
  market path and are strongly dependent. The floored grid treats them as
  independent draws, the conservative bound for v1. The unfloored grid takes
  the dispersion across one path as the whole variance, the lenient bound. For
  dependent trials the DSR lies between the two [INFERENCE].
- **N grid.** {1, 2, 3, 4, 5, 7, 10, 15, 21, 30, 46, 50, 100}, with markers:
  - per row, the agent's valid once-trained results on the window: A2C 5, PPO
    5, DDPG 4, TD3 3, SAC 4 (three sessions plus the 80-step trial), which sum
    to 21 [INFERENCE: counts read from the run inventory; the code rebuilds them
    from the blobs and reports any difference];
  - N = 21: all valid once-trained agent-session results on the window,
    including the 80-step SAC trial;
  - N = 46: all distinct results scored on the window: 21 once-trained, 23
    rolling and 2 LSTM. The inventory lists 26 rolling results, but RS9's DDPG,
    TD3 and SAC repeat RS8's [INFERENCE]; `a0_planning.out` block P5 prints 49
    because it counts the repeats.
- **Output.** DSR on the grid; the break-even N, the smallest integer N in
  1…1,000 with DSR < 0.95 (">1,000" if none); beside it, the PSR of the same
  stored Sharpe ratio, under the same moments and T, against 1/N's Sharpe in
  B (1.1049) and against SPY's 0.997196, each divided by √252; and the
  statement that seeds are not counted as trials (one session per row).
- **What it says.** The DSR tests SR > SR₀ in absolute terms, "against zero",
  not "beats 1/N". Every table labels it so.

### 7.5 Alpha conversions (A0.8)

- Linear: α_L = 252 · α_d (`scoring.py:156`, R0).
- Compounded: α_C = (1 + α_d)^252 − 1 (empyrical 0.5.5, v1).
- α_d = (1 + α_C)^{1/252} − 1.
- Inputs: v1's 12 alpha cells (Table 4, `main.tex:315–331`; the text values at
  `main.tex:63, 338, 340` repeat cells of the table), converted with the
  rounding interval [α − 0.005, α + 0.005] carried through; and R0's 16 alphas
  (`summary.json`: A and B from the seed-averaged series, C as a mean of
  per-seed values, and the LSTM).
- The benchmarks differ (SPY for v1, 1/N for R0). A0 converts conventions only,
  and every table says so.

### 7.6 Records from git (A0.1, A0.2, A0.7)

- **A0.1 trace.** For each of Table 4's 72 cells and Table 3's 63 cells, the
  stored value from the blobs of §5.2: trained-once rows from
  `2c4428f:rl_portfolio_trading.ipynb` cell 51 (annual and cumulative return,
  Sharpe, drawdown, six decimals) and cells 55–59 (alpha and beta, which only
  the tear sheets print), checked against `848a611` cells 51 and 61–62;
  retrained rows from `2c4428f:rl_portfolio_trading_phase2.ipynb` cells 40–44,
  checked against `2808b3b` cells 42–43 and `dbc9354` cells 44–46; LSTM rows
  from `e2c342b:LSTM_prediction.ipynb` cells 69–70; Table 3 from `e2c342b`
  cell 48 (`ret_df`). Where several copies hold a value, the copy with the
  most decimals is the stored value, and any copy that rounds differently is
  reported. Both values are expressed in the printed unit (per cent for
  returns and drawdowns), then the stored value is rounded to the printed
  number of decimals with Python's `decimal.ROUND_HALF_UP` (halves away from
  zero) on its printed string; a cell matches when the result equals the
  printed value. Output: the match count per table, every mismatch, and the
  scan of §5.2 for C-70.
- **A0.2 history.** The once-trained sessions S1–S6, the 80-step SAC trial and
  the rolling sessions RS1–RS9, rebuilt from the blobs (not copied from the
  inventory): per session the commit, blob, cell, agents, printed annual
  return and Sharpe; the printed `get_model` kwargs of each DDPG session; the
  one-pass DDPG, with its attribution by execution order stated; the trial
  counts of §7.4; and the 2021 README line "We beat 90% portfolio managers."
  (`2c4428f:README.md` line 2), recorded verbatim.
- **A0.7 reference points.** SPY's 2021 evaluation statistics (`848a611`
  cell 52); 1/N and the 100-shares-each basket from the stored state vectors
  (cell 48): bought at the 2019-01-02 close, valued at the 2020-12-31 close, no
  costs, exponent 252/505; cash; the one-pass DDPG; and the dollar value of the
  100-share cap at 2019-01-02 at 2021 levels (100 × the stored close).
  Written to the outputs: AMZN, NVDA and the basket total (§16, D11). The
  per-ticker closes are used in memory only: `history.json` records cell 48's
  state vectors by blob, cell and the sha256 of their printed string, not the
  prices themselves.
- **C-60.** Whether cell 52 of `848a611` calls `get_baseline(ticker="SPY", …)`.

### 7.7 Comparative readings (A0.9)

- **Unit and test.** Per-seed values; Welch t with Welch–Satterthwaite df
  (unpaired: comparisons between agents are exploratory), t CDF at non-integer
  df through the regularised incomplete beta. A Holm family is one claim × one
  metric × one setup: "DDPG highest" has six families of four comparisons (two
  metrics, three setups), "better balance" three families of two.
- **"DDPG highest"** (annual return; Sharpe): DDPG against each other agent.
- **"TD3 and SAC better balance"**: on −MDD, TD3 against DDPG and SAC against
  DDPG. The claim's symbol is joint; each agent's own symbol, from its one
  comparison unadjusted, is printed beside it. Sharpe and return/|MDD| are
  printed descriptively.
- **Order in the means.** A comparison's order "holds" when the claimed agent's
  seed mean is strictly greater, computed from `summary.json` values; an exact
  tie does not hold [INFERENCE: choice settled here].
- **Paired-by-seed sensitivity.** Paired t on per-seed differences (df 4), with
  the same Holm families and the symbols of §8.2 recomputed on it, printed as
  a sensitivity because of the seed effect (K10). It decides nothing.
- These readings are closed-form functions of K2 and are known (K21). A0
  reproduces them; it tests nothing new with them.

## 8. Reading rules, per claim

All A0 readings are post hoc. They are printed beside the lab-rule symbol and
are never called verdicts of a registered test (§14). The rules are applied in
the order written, and every rule's inputs are named.

### 8.1 Level cells (C-65, C-67, C-69, C-71, C-73; the level parts of C-05, C-07, C-81, C-83, C-89)

The level-cell rule is taken from the design of the dropped stage 2 (§15,
deviation 9) and is defined here in full, for annual return, Sharpe and −MDD,
at R0's five seeds per setup. For n per-seed values with mean m̄ and sd s, the
95% prediction interval for one run is PI = m̄ ± t₀.₉₇₅,ₙ₋₁ · s · √(1 + 1/n)
(3.0414 s at n = 5; §7.1). v1's printed value is used as written (55.51, not
55.512). "Inside" means L ≤ v1's value ≤ U, with the interval at full
precision. Where a reading would differ between v1's printed value and the
stored 2021 value, both are reported and the printed value decides. The
favourable side is higher for return and Sharpe, shallower for MDD (§6).

| Symbol | Condition |
| --- | --- |
| ✗ | v1's value lies above the 95% single-run PI (predictive p < 0.025) **and** above every seed |
| ✅ | v1's value lies inside the PI, **and** the same agent's seed-averaged series beats the setup's 1/N at Holm-adjusted p < 0.05 in F-1N, **and** the same agent's seed-mean ΔSharpe has a 95% interval above 0 (§7.2). The same for every level cell, −MDD included |
| ◐ | otherwise: inside without an edge ("◐ consistent" for a −MDD cell), or below the interval ("◐ below") |

✗ is checked first, then ✅, then ◐. With five seeds every seed lies within
(n − 1)/√n = 1.789 sd of the seed mean, inside the PI's 3.041 sd, so a value
above the interval is always above every seed: the conjoint condition changes
no K3 reading [arithmetic].

**✅ is practically unreachable here.** It needs a Holm-adjusted p below 0.05
in F-1N, while the smallest p seen so far, SAC B's at block 63, is 0.065 (K7;
U1). The level
readings are therefore effectively ✗ or ◐, and this file says so now.

**Printed beside each symbol:** the PI and its half-width; the predictive p and
its Holm adjustment over the setup's 15 cells; the rank p; the log-scale PI;
the common-exponent reading for annual return in A and B (§6); the lab-rule
symbol; the leave-one-out symbols; and whether the printed and the stored value
give the same reading. A ✗ whose Holm-adjusted predictive p is 0.05 or above
is worded "above the interval for this cell, not after adjustment over the
setup's 15 cells".

The text uses "the claim does not hold under R0's setup X, which differs from
v1's in …" (`.plan/lab-protocol.md:58–59`).

### 8.2 Comparative claims (C-05, C-81, C-89 "highest"; C-07, C-83 "better balance")

| Symbol | Condition |
| --- | --- |
| ✗ | some comparison reverses the order with Holm-adjusted two-sided Welch p < 0.05 |
| ✅ | the claimed order holds in every comparison, with Holm-adjusted one-sided Welch p < 0.05 in the claimed direction |
| ? | some comparison reverses the order in the seed means without significance: five seeds do not determine the order |
| ◐ | the claimed order holds in every seed mean, but not significantly |

The rows are applied in the order ✗, ✅, ?, ◐, which makes them a partition.
Holm runs within the claim × metric × setup family, over the two-sided p for ✗
and the one-sided p for ✅. For "better balance" the symbol is joint over TD3
and SAC.

### 8.3 Fidelity claims (no seed distribution; facts of the record)

| Claim | Rule | Label |
| --- | --- | --- |
| C-70 | every stored DDPG (retrained) MDD block found by the scan rule of §5.2 (seven distinct blobs over two paths) differs from the printed −33.52% by more than the rounding of 0.005 pp, and one stored value repeats across all blocks | "erratum confirmed" or "not confirmed" |
| C-60 | cell 52 of `848a611` calls `get_baseline(ticker="SPY", …)` | "benchmark was SPY" or not |
| C-61 | From each of Table 4's 12 rows' printed annual return g and Sharpe S, μ solves ln(1 + g) = μ − μ²/(2S²) − μ²/504. With printed α and β, the benchmark mean is μ_b = (μ − α_ann)/β, where α_ann is α under the linear reading and 252·((1 + α)^{1/252} − 1) under the compounded one. Rounding intervals (±0.00005 for g, ±0.005 for S, α and β) are carried by evaluating μ_b at the 16 corners of each row's box [INFERENCE: μ_b is monotone in each argument for β > 0]. The reading is "compounded" if the 12 rows' μ_b intervals intersect under the compounded reading and not under the linear one. Cell 52's SPY gives an independent μ_b by the same relation | "compounded, against SPY, rf 0" or "not established" |
| C-85 | between `3b608ce` and `848a611` the only printed DDPG configuration change is `buffer_size` 100000 → 10000, and the retrained notebook uses one DDPG configuration in both slices | "withdrawn as worded: one DDPG configuration served both retraining slices, and the once-trained configuration changed after test-period results had been printed" or "not established" |
| C-51 | 100 × the 2019-01-02 stored close per ticker | a value, no symbol |

Every outcome in this table is known at registration (K13–K15, K27). A0
reproduces these facts from committed git objects with new code; it does not
test them. The tables print them under "reproduced", not "tested".

### 8.4 Limitation claims (C-93, C-94)

| Claim | Rule |
| --- | --- |
| C-93 | "supported" if, in every setup, the registered MDE₈₀ (unadjusted, from the primary se) exceeds v1's implied edge over 1/N for every agent with a positive edge, so that the window cannot resolve v1's own edges; "partly" otherwise. The regime clause ("may not generalize") cannot be tested on 2019–2020 data and is stated as such. Known at planning values (K24): "supported", unless a registered SE comes in at least 24% below its planning value. The reading describes the window's power; it is not a test |
| C-94 | Per agent and setup, v1's printed retraining Δ (+9.36, +4.27, −25.69, −0.11, +1.49 pp for A2C, PPO, DDPG, TD3, SAC) against the 95% interval for the difference of two independent single runs, ±t₀.₉₇₅,ₙ₋₁ · sd · √2 (±3.926 sd at n = 5), with the between-seed sd of annual return. "Within seed noise" if the absolute value of Δ is at most the half-width. C-94 reads "supported" if, in the headline setup B, at least three of the five Δ lie inside; A and C are printed beside it. Known (K23): B 5 of 5 inside, A 4 of 5 (DDPG outside), C 3 of 5 (A2C and DDPG outside). The reading is therefore printed under "reproduced", not "tested". Printed with it: R0's sd comes from setups that are not v1's, and each v1 Δ also mixes a buffer change (10000 against 100000) with a second unseeded fit |

### 8.5 How readings enter the ledger

A0 changes no ledger status by itself. C-05, C-69, C-81 and C-89 read
"withdrawn (obtained after earlier configurations were scored on the test
window; not reached under R0's settings)" on the run-history evidence (K15),
which is v2's stated basis.
"Not reached" holds for the annual return of 55.51%, which no seed of R0's
runs reached. It does not hold for the Sharpe ratio of 1.38: DDPG's seed 0 in
setup A reached 1.4252 (`summary.json`; `registration_checks.out`, block C2),
so the Sharpe parts of C-05, C-69 and C-81 are not withdrawn on R0's
evidence, and the text says so. A0's readings are printed in v2's Appendix C beside R0's
lab-rule symbols. No test of these claims with new runs is planned
(`.plan/decisions.md`, 2026-11-29).

## 9. Smallest detectable effect

The primary comparison is the seed-averaged ΔSharpe against 1/N in setup B.
Planning values from the committed curves (B = 2,000, block 8, seed 0):

| Agent (B) | Correlation with 1/N | SE of Δ | MDE₈₀, one-sided 5% | MDE₈₀ at Holm's first bar (15) | v1's implied edge | Power against it, unadjusted | Power at Holm's first bar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A2C | 0.976 | 0.145 | 0.360 | 0.515 | −0.285 | – | – |
| PPO | 0.969 | 0.189 | 0.469 | 0.672 | −0.015 | – | – |
| DDPG | 0.962 | 0.173 | 0.431 | 0.615 | +0.275 | 0.48 | 0.13 |
| TD3 | 0.968 | 0.147 | 0.365 | 0.523 | +0.265 | 0.56 | 0.18 |
| SAC | 0.955 | 0.189 | 0.469 | 0.672 | +0.225 | 0.33 | 0.06 |

In A the SEs are 0.345–0.524 (MDE₈₀ 0.86–1.30). In C they are 0.095–0.168
(MDE₈₀ 0.24–0.42). The Holm column is 3.5547 × SE; the last column is
Φ(edge/SE − 2.7131).

[INFERENCE] The window can detect a Sharpe edge over 1/N of about 0.36–0.47 in
B at 80% power before multiplicity, and about 0.52–0.67 after Holm. Under the
registered Holm decision, the chance of detecting v1's own implied edges, if
they were true, is 0.06–0.18. v1's largest implied edge, 0.275, is below both.
So a non-rejection reads "no evidence of an edge; edges above X are excluded at
80% power", never "no skill". The A0 run replaces these planning values with
the primary bootstrap's SE ([A0:T7]) and the detectable edges that follow
from it ([A0:T7-MDE]).

For the level cells, the PI half-width of 3.0414 sd is the threshold an excess
must cross, not a detectable effect: a true excess of that size is called
"above" with probability 0.557. The excess over the seed mean detected with
80% power is **4.120 sd** (4.758 at n = 4, 3.303 at n = 10, 3.027 at n = 20).
For DDPG's annual return that is 24.1 pp (A), 34.4 pp (B) and 22.2 pp (C),
against half-widths of 17.8, 25.4 and 16.4 pp. For DDPG's Sharpe it is 0.77
(A), 0.72 (B) and 0.69 (C), against half-widths of 0.57, 0.53 and 0.51.
DDPG's B excess in annual return is 2.99 sd; the rule calls a true excess of
that size "above" with probability 0.542.

## 10. Code to write and merge after this file

Nothing in this section may be written into the repository or run on the
inputs before this file merges (`.plan/lab-protocol.md:39–41`).

### 10.1 What exists and is reused

| Path:lines (at `e965b20`) | What | Use in A0 |
| --- | --- | --- |
| `rl/bench/scoring.py:81–90` | per-period and annualised Sharpe, rf 0, std ddof 1 | metric definition |
| `rl/bench/scoring.py:93–108` | Newey–West (Bartlett) t of the OLS intercept; lag `floor(4(n/100)^(2/9))` at line 98 | lag rule of the delta-method column |
| `rl/bench/scoring.py:111–165` | `metrics`: cagr (136), sharpe (138), max_drawdown (140), beta (148), alpha = intercept × ppy (156, linear) | level metrics; the linear alpha convention |
| `rl/bench/scoring.py:168–189` | `probabilistic_sharpe` (sample skew and non-excess kurtosis; √(n − 1)) | PSR formula |
| `rl/bench/scoring.py:192–216` | `deflated_sharpe` (Euler–Mascheroni form; N = 1 gives PSR against 0) | DSR formula |
| `rl/bench/scoring.py:219–232` | `_stationary_indices` | R0's test; the seed-mean bootstrap |
| `rl/bench/scoring.py:235–289` | `sharpe_difference`: one-sided, centred, unstudentised, p = (1 + b)/(B + 1) | R0's test at B = 20,000 and the block grid |
| `rl/trade/metrics.py:33, 50, 80, 129, 136` | annual return, Sharpe, maximum drawdown, skew, kurtosis (excess) | definitions; kurtosis never passed to PSR/DSR |
| `rl/bench/leaderboard.py:238–242` | the board's DSR variance, floored at 1/n | the primary variance of A0.6 |
| `reports/r0-wang-zhang-2026/evidence/analyze.py:59, 64–79, 107–152, 234–243` | `_T975`, `seed_stats`, the seed-averaged series (127), `judge` | K reproduction; the lab-rule symbol |
| `reports/r1-finrl-ensemble/evidence/l2.py:248–264` | `paired_difference` | pattern of the seed-mean bootstrap |
| `rl/bench/verdicts.py:152–157` | `load_reports` globs every `reports/*/claims.json` into the generated README | reason A0 writes `readings.json`, not `claims.json` |

The lock (`requirements.txt`) pins numpy 2.5.3, pandas 3.0.5 and matplotlib
3.11.2 and has no SciPy, lxml or bs4. The A0 statistics and extraction code
uses numpy and the standard library only; `figures_a0.py` adds matplotlib
[INFERENCE: an unpinned package would make the result depend on its version].

### 10.2 What must be written (in `reports/r7-wang-zhang-retest/evidence/a0/`)

| File | Content |
| --- | --- |
| `inputs.json` | expected sha256 of each §5.1 file; commit:path and blob id of each §5.2 object; the scan rule's two paths and seven expected blobs |
| `v1_cells.json` | v1's Table 4 (72 cells, `main.tex:315–331`) and Table 3 (63 cells, `main.tex:227–247`) and the text numbers of §2, each with its line, the printed string and the parsed value; the eprint and `main.tex` sha256 |
| `check_v1_cells.py` | `--eprint PATH`: checks the eprint's sha256, extracts `main.tex`, checks its sha256, and checks that every printed string of `v1_cells.json` occurs on its line. Writes `v1_cells_check.txt`. It is run once, outside Steps 0–11; its output is committed with the code |
| `git_records.py` | reads blobs with `git cat-file blob`, parses notebook JSON, stream text and HTML tear-sheet tables (`html.parser`), and pyfolio performance blocks. Outputs: Table 4 and Table 3 stored cells; every stored DDPG (retrained) block by the scan rule; the session history S1–S6, the 80-step trial and RS1–RS9; printed `get_model` kwargs; the cell 48 state vectors; SPY cell 52; the one-pass DDPG; the README line. Writes `history.json` |
| `stats_a0.py` | exact t quantiles through a regularised incomplete beta (continued fraction); Student t and normal CDFs; PI, CI, rank and predictive p; the lab-rule symbol (`analyze.py:234–243` logic); Welch t with Welch–Satterthwaite df; paired t; Holm; Friedman; the delta-method SE with Bartlett HAC; the studentised circular block bootstrap and the Politis–White–Patton block (§7.2); StepM and SPA_c (§7.2); Jobson–Korkie with Memmel's correction; minimum track record; PSR and DSR from moments; alpha conversions; autocorrelations and Lo's η |
| `run_a0.py` | CLI `--check-inputs`, `--out DIR`, `--boot 20000`, `--seeds 0 1`; runs Steps 0–10; exit code 2 on any gate failure; writes `manifest.json` (no timestamps), `run_times.json`, `history.json`, `summary.json`, `readings.json`, `tables.md` and `run.log` |
| `figures_a0.py` | four SVG figures, with `matplotlib.rcParams['svg.hashsalt']` fixed and `metadata={'Date': None}` so that reruns are byte-identical: `ddpg_sessions.svg` (DDPG's once-trained value across the 2021 sessions against R0's seed distributions), `seed_distributions.svg` (annual return and Sharpe per agent and setup, v1's value marked), `seed_mean_equity.svg` (seed-mean equity with 1/N, 2019–2020), `cap_value.svg` (the cap's dollar value for AMZN, NVDA and the basket total at 2019-01-02, 2021 levels) |
| `README.md` | the reproduction commands of §11 |

**CI.** A job `a0` in `.github/workflows/tests.yml`, landing in the code PR:
`actions/checkout@v4` with `fetch-depth: 0`, Python 3.13, the lock's
`torch==2.14.1` from the CPU index (as the test job installs CPU PyTorch),
then `pip install -r requirements.txt` and `pip install -e . --no-deps`, so
that it runs on the lock and not on the ranges of the matrix job. It sets `A0_FULL=1` and `CI=true` and runs the three
A0 test files. The matrix job keeps running `test_a0_stats.py`, which needs
neither history nor the lock.

### 10.3 Tests (in `tests/`)

| Test file | Checks |
| --- | --- |
| `test_a0_stats.py` | t quantiles 2.7764451052 (df 4) and 3.1824463053 (df 3), and the Welch-df CDF, against SciPy when present (`pytest.importorskip`), else against hard-coded values; PI multiplier 3.0414 at n = 5; R0's test reproduces SAC B p = 0.132934 (= 266/2001) at seed 0, B = 2,000, block 8; Jobson–Korkie reproduces z = 1.033, p = 0.1508 for SAC B; Friedman on R0's per-seed Sharpe reproduces 0.019896 for A; the unrounded automatic length b̂ of a Gaussian AR(1) with φ = 0.5 and n = 20,000 (unit innovations, `default_rng(0)`) lies within 5% of the analytic (1.5 · (2φ/(1 − φ²))²)^{1/3} · n^{1/3} = 37.6 (the prototype gives 36.76); PSR at T = MinTRL equals 0.95; A0's DSR from a synthetic series' own sample skew and non-excess kurtosis equals `scoring.deflated_sharpe` on that series to 1e-12; alpha round trip and K13's values; Holm on a known vector. **Size test, only when `A0_FULL=1`:** 1,000 simulated pairs of 504 iid bivariate normal returns with unit variance, correlation 0.96 and equal per-period Sharpe 0.07, all drawn from one `default_rng(0)`; each pair is tested by the primary test at its own automatic block with B = 1,999 and bootstrap generator seed i for pair i; it passes if the one-sided 5% rejection rate lies in [0.03, 0.08]. A failure is reported in the code PR, never met by widening the band |
| `test_a0_records.py` | skipped when `git cat-file -e 848a611` fails, **unless `CI=true`, when it fails instead**, so that a shallow checkout cannot pass it vacuously. DDPG once-trained 0.555118 / 1.422632 / 1.384265 / −0.335161; TD3's 1.368851 and SAC's 1.326743 from `2c4428f` cell 51; the seven stored DDPG (retrained) blobs and their −27.696% to three decimals; SPY 0.244922; the 72 / 63 trace counts of K14; the session values, including S3's, and the K16 Sharpe ratios rebuilt from blobs |
| `test_a0_reproduce.py` | only when `A0_FULL=1`: `run_a0.py` on the committed inputs reproduces the committed `summary.json`. Statistics without resampling match within 1e-9. Bootstrap p-values, quantiles and standard errors match within 1e-9 when numpy equals the lock's version, and otherwise within 3 Monte Carlo SEs (√(p(1 − p)/B) for a p-value) |

`pytest.ini` registers no markers, and CI runs every test, so the long tests
are gated by `A0_FULL`, not by a mark.

## 11. Procedure and outputs

### 11.1 Order of steps

| Step | Content | Gate |
| --- | --- | --- |
| 0 | Check the hash of every §5.1 file and the existence and id of every §5.2 object | any mismatch or missing object: stop (X1) |
| 1 | `run_a0.py` runs `reports/r0-wang-zhang-2026/evidence/analyze.py` in a subprocess, then `git diff --exit-code -- reports/r0-wang-zhang-2026`, and classifies any diff by field | a diff in a field A0 reads (in `summary.json`: `per_setup.*.*.{sharpe, annual_return, max_drawdown}.values`, `delta_sharpe`, `p_value`, `avg_sharpe`, `alpha`, `beta`, and `share_env_one_over_n`): stop (X2). A diff elsewhere is recorded in `run.log`, reported as a finding about R0 at the code commit, and A0 continues on the hash-pinned committed files. Either way the working tree is restored with `git checkout -- reports/r0-wang-zhang-2026` before Step 2 [INFERENCE: `analyze.py` imports `rl.bench.leaderboard` and `scoring`, which later PRs may change, as #146, #147 and #154 did] |
| 2 | A0.1, A0.2, A0.7: extract the 2021 records into `history.json` | a missing object: those items are marked "not run" |
| 3 | A0.3: seed statistics, PI readings, lab-rule symbols, leave-one-out, Friedman | – |
| 4 | A0.4 primary: F-1N, generator seeds 0 and 1, Holm; written to disk | – |
| 5 | A0.4 secondary: block grid, R0's test, seed-mean estimand, delta-method HAC, Jobson–Korkie, per-run tests, autocorrelation; StepM and SPA_c if triggered | – |
| 6 | A0.5: SE, MDE, power, minimum track record | – |
| 7 | A0.6: DSR grids | – |
| 8 | A0.8: alpha conversions | – |
| 9 | A0.9: comparative readings | – |
| 10 | Assemble `summary.json`, `readings.json` and `tables.md`; draw the figures | – |
| 11 | Repeat Steps 0–10 in a fresh worktree at the same commit; every output except `run_times.json` and `run.log` must be byte-identical | otherwise X5 |

The analyses are deterministic, so the order affects no number. It matters
only so that no secondary result is written before the primary one. That is a
weak safeguard, because every step runs in one invocation [INFERENCE].

### 11.2 Commands (after the code PR merges; `[A0-CODE]` is that `main` commit)

```text
git clone <repository> && cd RL-pricing && git checkout [A0-CODE]   # full history; never --depth
python -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/pip install -e . --no-deps
PYTHONPATH=$PWD .venv/bin/python reports/r7-wang-zhang-retest/evidence/a0/run_a0.py --check-inputs
PYTHONPATH=$PWD .venv/bin/python reports/r7-wang-zhang-retest/evidence/a0/run_a0.py --out reports/r7-wang-zhang-retest/evidence/a0 --boot 20000 --seeds 0 1
PYTHONPATH=$PWD .venv/bin/python reports/r7-wang-zhang-retest/evidence/a0/figures_a0.py --out reports/r7-wang-zhang-retest/evidence/a0/figures
A0_FULL=1 .venv/bin/python -m pytest -q tests/test_a0_stats.py tests/test_a0_records.py tests/test_a0_reproduce.py
git status --short reports/r0-wang-zhang-2026   # must print nothing
```

`--check-inputs` runs Step 0 alone. The `--out` command runs Steps 0–10,
Step 1's re-run of R0's `analyze.py` and the restore of R0's folder included.
Then repeat the last four commands in a second fresh worktree at the same
commit and compare the sha256 of every output except `run_times.json` and
`run.log` (Step 11).

### 11.3 What every run keeps, and how the evidence is assembled

- `manifest.json`: input hashes, blob ids and the sha256 of their bytes, the
  code commit, Python, numpy and pandas versions, platform, B, generator seeds,
  block rules;
- `run_times.json`: UTC start and end times, kept apart so that Step 11 can
  compare every other file byte for byte;
- `history.json`: every value extracted from git, with commit, blob, cell and
  the raw printed string;
- `summary.json`: every statistic of §7, keyed by item (A0.1–A0.9) and cell;
- `readings.json`: one record per claim, cell and setup, in the field layout of
  `.plan/lab-protocol.md:109` (`id, quote, source, metric, claimed, ours, ci95,
  level`), with the field `verdict` renamed `reading`, plus `status: "post
  hoc"`, `rule`, `lab_rule_symbol`, `pi`, `rank` and `half_width`. `level` is
  "L2" for §8.1, §8.2 and §8.4 (they rest on R0's L2 runs) and "record" for
  §8.3 [INFERENCE: choices settled here];
- `tables.md`: generated from `summary.json` only, each row carrying its key path;
- `figures/*.svg` and `run.log` (stdout and stderr).

`run_a0.py` writes `summary.json` first. Every other file is derived from it,
`history.json` and the inputs. No number is typed by hand. v2's text cites
each A0 number by file and key path. The outputs are committed in a third
PR, after this file and the code; its message records the code commit, this
file's commit and both run hashes.

**Amendments before the run.** A choice the code PR finds unsettled, or a
correction to this file, is made in a dated addendum,
`reports/r7-wang-zhang-retest/addendum-<date>.md`, merged in its own PR before
Step 0 runs. The addendum states that no output exists yet. It changes no claim,
reading rule, family, input or B. This file is not edited after it merges. That
is how R1, R3 and R5 amended
(`reports/r1-finrl-ensemble/addendum-2026-11-07.md:3–8`;
`reports/r3-tradingagents-live/addendum-2026-11-02.md:3–7`;
`reports/r5-finrl-deepseek/addendum-2026-11-02.md:3–7`). A change after any
output was read falls under X4.

## 12. Compute

**Basis**, measured on synthetic returns of length 504 with numpy 2.5.3: one
call of `scoring.sharpe_difference` at B = 20,000 took 0.15–0.18 s (0.18 s when
`a0_planning.py` was first run on 2026-11-22, 0.16 s in the committed
`a0_planning.out`, regenerated on 2026-11-29; 0.154 s on R0's committed SAC B
series, timed in the checks of 2026-11-23); the studentised prototype at
B = 20,000 took 0.30–0.36 s at blocks 4, 8 and 16 (0.30–0.32 s in the
committed output). The times below use 0.15 s.

| Part | Calls | Time |
| --- | --- | --- |
| Primary | 16 series (F-1N's 15 and the LSTM) × 2 generator seeds = 32 studentised calls | about 11 s |
| Studentised grid | 16 × 6 = 96 calls | about 32 s |
| R0's test, 7 blocks | 16 × 7 = 112 calls | about 17 s |
| Seed-mean estimand | 15 paired bootstraps over five seeds and 1/N, B = 20,000 | about 15 s [INFERENCE: six series per resample] |
| Per-run tests | 80 runs × (1 studentised + 1 unstudentised) | about 40 s |
| Size test (`A0_FULL=1` only) | 1,000 studentised calls at B = 1,999 | about 35 s |

The rest takes seconds: git extraction of about 40 notebook blobs, the DSR
grid, conversions, Welch and leave-one-out, figures, and the Step 1 re-run of
`analyze.py`. One full pass is about 2 minutes on one core, and 4–8 minutes at
2–4× contention (`reports/r1-finrl-ensemble/preregistration.md:577–578`). With
the Step 11 pass and the tests, the total is under 30 minutes of wall time and
under 0.2 CPU-hours [INFERENCE from the measured calls].

**Where.** The canonical outputs are produced on the Apple M5 laptop with the
`requirements.txt` lock. A0 is single-threaded and fits beside other runs. CI
re-runs `test_a0_reproduce.py` in the `a0` job (ubuntu x86_64, Python 3.13,
the lock, full history). The matrix job is not used for it, because it
installs `requirements.in`'s ranges on Python 3.10, 3.13 and 3.14
(`tests.yml:76, 87`), and numpy 2.5.3 may not install on 3.10 [INFERENCE].
Floating-point summation can differ in the last bits across architectures
[INFERENCE], and one resample that flips moves a bootstrap p by 1/(B + 1) =
5.0e-5. Hence the two tolerances of §10.3. A CI failure is reported, and the
laptop outputs stay canonical.

## 13. Threats to validity, and when A0 is void

### 13.1 Threats

1. **Post hoc throughout.** The data, R0's runs and many statistics were seen
   before this file (§1, §3.1). The rule choices (the PI rule, B as headline,
   the C-07 reading, the C-93 and C-94 thresholds) were made in view of K
   items. All three setups and the lab-rule symbol are printed beside every
   reading, and every K item is shown as known.
2. **R0's setups are not v1's.** They differ in fills, hyperparameters, steps,
   update schedule, normalisation, evaluation mode, reward scale, env
   accounting and price levels, and A adds a turbulence rule. A0's readings are
   about v1's numbers against R0's distributions, not about v1's method.
3. **Five seeds.** The PI half-width is 3.04 sd and the rank floor 1/6. A
   reading of "inside" carries little information.
4. **Dependence.** A and B are the same policies, and seeds may share an effect
   (K10). Holm is valid under dependence. The PI assumes exchangeable seeds;
   the paired-by-seed sensitivity of A0.9 shows how much that matters.
5. **Weak provenance of R0's records** (§5.5). A0 inherits it and says so.
6. **Bootstrap assumptions.** Stationarity across a window that holds the 2020
   crash; a heuristic block rule for a Sharpe difference; studentisation
   through a block variance estimator specified here. The grid and three
   analytic columns bound the sensitivity.
7. **Holm is conservative** for 15 highly correlated tests. The expected result
   is a non-rejection, so conservatism is the direction that could hide an
   effect. The unadjusted p and the per-setup Holm are printed; StepM and SPA_c
   run if some unadjusted p is below 0.05.
8. **DSR inputs.** Normal moments stand in for v1's unknown skew and kurtosis.
   Var-3 rests on four values, one printed to two decimals. The trial count is
   a lower bound: adaptive search is not captured by counting runs.
9. **Parsing 2021 outputs.** HTML tear sheets are parsed by new code. The
   K14–K16 checks against three earlier extractions guard against parse errors.
10. **Rounding.** v1's printed values are rounded to two decimals; stored
    values are used for computations, and differing readings are shown.
11. **Licence.** Per-ticker cap values at 2021 levels equal 100 × a Yahoo close.
    The prices are in the repository's public 2021 history, but republishing
    them per ticker touches "No redistribution of vendor prices"
    (`.plan/lab-protocol.md:98`); §16, D11.
12. **Not done.** The Harvey–Liu haircut, PBO by CSCV, a 2019-against-2020 rank
    check, Ledoit and Wolf's calibrated block choice, and fixed-b critical
    values for alpha are not in A0.
13. **The PI assumes normal, exchangeable seeds.** With n = 5 neither can be
    checked. Seed 0 was best for every agent in A (K10), and drawdowns are
    bounded and skewed. The rank p (distribution-free, floor 1/6) and the
    leave-one-out readings show how much a reading depends on one seed.
14. **Estimand.** F-1N uses the seed-averaged series, which is up to 0.097
    Sharpe above the per-seed mean (K25). Its use favours the agents, so a
    non-rejection on it is the conservative statement for "no agent beats
    1/N". The seed-mean column gives the single-agent estimand that matches
    v1's single runs, and ✅ needs both.
15. **Few blocks at long block lengths.** Columns with l < 20 are flagged and
    never quoted alone.
16. **The checks themselves looked.** K19–K27 were computed from committed
    records before this file, and the checks of this file recomputed parts of
    K7, K8, K10, K14, K15 and K17 (`registration_checks.out`). They are listed
    as known and add to the post hoc character of the rules in §8.

### 13.2 Void conditions (decided before any output is read)

- **X1, input mismatch.** Any §5.1 hash or §5.2 blob differs or is missing. If a
  blob is missing, only the items that depend on it (A0.1, A0.2, A0.7) are void
  and marked "not run".
- **X2, R0 does not reproduce.** Step 1's diff touches a field A0 reads, or a
  curve-derived statistic differs from `[S]` by more than 1e-4. A0 then stops;
  v2 reports the failure and cites no A0 number. A diff confined to other
  fields is reported, and A0 continues.
- **X3, order broken.** Any A0 code or output was committed to `main` before
  this file merged. A0 is then labelled "unregistered", and v2 says so in its
  registration-status table.
- **X4, analysis changed after outputs.** A rule, family, B, block rule or input
  changed after any output was seen. The changed item is labelled exploratory
  and listed under "Deviations" with its date, and the registered version is
  still reported.
- **X5, no byte identity.** Step 11's two runs are not byte-identical on the
  canonical platform, outside `run_times.json` and `run.log`. The cause is
  found and fixed in a dated deviation, and the run is repeated.
- **A K item does not reproduce.** The mismatch is investigated and reported
  beside the K item; it voids nothing by itself.

## 14. What is post hoc, and how the documents say so

A0 adds no data and cannot discover anything about the agents. Its role is to
fix the definitions of v2's descriptive analyses before the remaining
statistics are computed, and to make every A0 number in v2 reproducible from
committed records.

Wording rules, for this file, `readings.json`, R7's other files and v2:

1. Every A0 table, figure and reading carries "post hoc". `readings.json` sets
   `status: "post hoc"` per record.
2. Neither "pre-registered" nor "confirmatory" is used for A0. Its status in
   v2's registration-status table reads: "analysis specified on 2026-11-29
   (commit [A0-REG]), after R0's results and the values listed in its §3.1 were
   known; analysis code committed afterwards".
3. The PI rule is stated as a deviation from the lab's rule, with the lab symbol
   beside it.
4. Non-rejections read "no evidence of …; differences above X are excluded at
   80% power".
5. The headline-setup choice (B) is disclosed with its known consequence for
   55.51% (K3), and the B reading is quoted with its predictive p of 0.0263
   (K19). Both readings of 55.51% are stated together: no seed of R0's runs
   reached it, and under the seed-distribution rule it lies above the
   five-seed interval in A and C and inside it in B.
6. The text quotes the primary column of each analysis; a secondary column is
   quoted only beside the primary, never alone. R0's p = 0.133 appears, if at
   all, only beside A0's primary p.
7. Every interval and test names its unit and its source of variability: seeds
   (training noise on one market path) or trading days (market noise).
8. The withdrawal of the headline rests on the run history (K15); no R0
   statistic is needed for it.

## 15. Deviations declared in advance

From `.plan/lab-protocol.md`:

1. **✗** rests on the seed distribution (above the PI and above every seed),
   not on "no seed reaches the claimed value" (`:55`).
2. **✅'s "our 95% interval"** (`:53`) is the single-run PI, because v1's values
   are single runs; ✅ also needs the per-seed mean to show an edge.
3. **p is Holm-adjusted** over F-1N.
4. **The Sharpe-difference test** is the studentised circular block bootstrap,
   not the protocol's "paired stationary bootstrap" (`:91`), which runs as a
   column.
5. **Comparative ✗** needs a Holm-significant reversal, not only the "opposite
   direction" (`:55`). With five seeds an observed order is mostly noise
   [INFERENCE].
6. **Readings are stored in `readings.json`**, not in `claims.json`, so that
   post hoc readings do not enter the generated verdict table
   (`rl/bench/verdicts.py:152–157`). R0's `claims.json` is untouched.

From Ledoit and Wolf (2008):

7. They choose the block by calibration (their §3.2.2 and Algorithm 3.1): a
   semi-parametric model is fitted to the observed return pairs, K
   pseudo-series are drawn from it, the nominal 1 − α interval is computed at
   each b of a grid on every pseudo-series, and the b whose share of intervals
   containing the observed Δ_m is closest to 1 − α is used. Their
   applications use a VAR(1) with stationary-bootstrap residuals,
   1 − α = 0.95, the grid {1, 2, 4, 6, 8, 10} at T = 120 and K = 5,000 (their
   §5); for daily data they suggest a bivariate GARCH model. A0 uses the
   Politis–White–Patton rule on the linearised series, which targets the
   variance of a mean and is a heuristic for a Sharpe difference. The block
   grid bounds the choice.
8. A0 resamples and studentises each resample as Ledoit and Wolf do (their
   §3.2.2 and equation (8)): circular blocks of return pairs at a fixed b,
   and the block-mean estimator of Ψ at the same b, centred at the
   resample's means. A0's t* is their centred statistic, signed. The original
   statistic is studentised differently. Their standard error s (equation
   (5)) uses a kernel estimate of Ψ with the prewhitened quadratic-spectral
   (QS) kernel of Andrews and Monahan (1992), which they propose in §3.2.2
   (footnote 6 finds the prewhitened Parzen kernel similar). A0 uses the
   block-mean estimator at b for the original series too. A0's se therefore
   changes with b, and at b = 1 A0's test is a one-sided form of their i.i.d.
   bootstrap (§3.2.1), which their simulations find liberal for time series
   (§4.3); their s does not depend on b. Their test is two-sided: H0: Δ = 0
   is rejected when the symmetric interval of their (7), Δ_m ± z* · s with z*
   the 1 − α quantile of |t*|, excludes 0, and Remark 3.2 gives the matching
   p-value over M resamples, their (9): (1 + #{|t*| ≥ |Δ_m|/s})/(M + 1).
   A0's p is the one-sided form, (1 + #{t* ≥ t_obs})/(B + 1) with
   t_obs = Δ_m/se, and A0's interval, before the rescaling of §7.2, is (7)
   with A0's se in place of s. Counting a resample whose se* is not finite
   and positive as t* = +∞ is A0's rule; they state none. Their asymptotic
   test (§3.1) scales a kernel estimate of Ψ by T/(T − 4) and gives a
   two-sided normal p, with the QS kernel and its prewhitened form in their
   simulations (§4.1); A0's delta-method column uses Bartlett weights at
   L = 5 and 29, without prewhitening or that factor, and a one-sided p. The
   test is therefore described as "a studentised circular block bootstrap
   after Ledoit and Wolf (2008), as specified in this file", never as their
   test.

From the design of the dropped stage 2:

9. **The level-cell rule of §8.1 is taken from the design of stage 2**, which
   the owner dropped on 2026-11-29 (`.plan/decisions.md`; the design is on
   record in #159). With stage 2 dropped, the rule's definition is brought
   into §8.1 instead of being cited from that design. The interval, the use
   of the printed value, the meaning of "inside" and the rule for printed
   against stored values are the design's words, with "reading" for its
   "verdict", five seeds for its twenty, and its alpha and beta cells left
   out. Two of its clauses are not taken: the annualisation of annual return
   at 252/505, because A0 reads R0's committed per-seed values at R0's
   exponent and prints the common-exponent reading beside them in A and B
   (§6); and the exception for C-70's drawdown, because C-70 is read for
   fidelity here (§8.3). The symbols use F-1N where the design used its own
   family of tests against 1/N, add "◐ below", and drop its "?" for a cell
   with fewer than 10 finished seeds or a failed gate: every A0 cell has five
   seeds and no gate.
10. The best-of-k bounds and the replay symbol that the stage-2 design printed
    beside its level cells are not computed at five seeds; A0 has no replays.
11. Holm for the predictive p runs over each setup's 15 cells, not over the
    stage-2 design's 36.

Other:

12. The minimum track record and the PSR against a benchmark's Sharpe ignore the
    correlation with that benchmark, because v1's daily returns are not stored.
13. C's annual-return cells compare a window that starts one session earlier
    than v1's.

## 16. Decisions settled in this file, with their defaults

Each settles a choice that the A0 specification, in the private notes, left
open or set by default. The owner's decisions of 2026-11-29
(`.plan/decisions.md`) settle D1 and D2. Every other default stands unless
`.plan/decisions.md` says otherwise before this file merges.

| # | Decision | Default used here |
| --- | --- | --- |
| D1 | Report id and file | `reports/r7-wang-zhang-retest/preregistration.md`: report R7, decided 2026-11-29 |
| D2 | Timing | registered 2026-11-29, with no further wait (decided 2026-11-29); code, run and outputs as `.plan/paper-v2.md` proposes (§17) |
| D3 | Headline setup | B, with A and C beside, disclosed as chosen in view of K3 |
| D4 | Rule for level cells | the level-cell rule of §8.1, taken from the design of the dropped stage 2 (§15, deviation 9), with the lab symbol beside |
| D5 | Meaning of "better risk–return balance" | a shallower drawdown than DDPG, the one dimension on which v1's own table supports the claim (its Sharpe ratios 1.37 and 1.33 are below DDPG's 1.38). Accepted as post hoc: it was chosen with B's drawdown means known, and under it the claim reads ? in every setup (K21) |
| D6 | Primary test for F-1N | the studentised circular block bootstrap at the automatic block, B = 20,000, over the 15 DRL cells; the LSTM outside; R0's test and the seed-mean estimand as columns; StepM and SPA_c only if an unadjusted primary p is below 0.05 at generator seed 0 or 1 |
| D7 | Where readings are stored | `evidence/a0/readings.json`; R0's `claims.json` untouched |
| D8 | DSR inputs | normal moments primary; variance max(V, 1/T), which equals Var-1 here; unfloored Var-2 to Var-4 as a labelled sensitivity; markers N = 4, 21, 46 and the per-row counts |
| D9 | CS230 comparison in A0.1 | not run: A0 uses committed records only, and the CS230 copy is not in the repository. A0.1 compares v1 with the stored notebook outputs; v2 cites the CS230 match from the private notes, which are not in the repository; the copy is held there with sha256 `1169ac41624b1e0cf35dbdf2302c5f8aea202cadc5a88b630667243e2786f18b`. The comparison is not added to A0 later: an addendum adds no input (§11.3) |
| D10 | v1's source | only `v1_cells.json` and the two hashes; the check runs once from arXiv's source and its output is committed with the code; v1's source is not committed. v2's source is under `docs/paper/`, public as a draft from 2026-11-29 |
| D11 | Per-ticker cap values | published: AMZN ($153,913 per session at 2019-01-02), NVDA ($13,541.98) and the basket total ($335,358.52; AMZN 45.9%); no other per-ticker value or price is written to any output, `history.json` included (§7.6). Other per-ticker values only if the owner confirms, before the code PR, that `.plan/lab-protocol.md:98` allows prices already in the public 2021 history ([OWNER:D11]; whiteboard row 24) |
| D12 | The 2021 README line | in `history.json` and in v2's Appendix B, in one neutral sentence |
| D13 | Alpha convention in A0 tables | both, labelled, with conversions |
| D14 | Canonical platform | laptop outputs canonical; CI checks them with the tolerances of §10.3 |
| D15 | Report cap | R7's December work (code, run and outputs) is an explicit exception to the one-report-a-month cap, recorded in `.plan/decisions.md` (whiteboard row 18, open). Nothing in the analysis depends on it |
| D16 | Primary estimand | seed-averaged series for F-1N; the per-seed mean must also show an edge for ✅; both printed. The choice is final when this file merges: swapping them would change the family, which no addendum may do (§11.3) |
| D17 | Ledoit and Wolf's studentisation and calibration | the declared deviations 7 and 8 of §15 stand; no calibrated block column is run. Both are stated from their paper as printed in its working-paper version; the journal version has the same cited passages, numbered as Sources gives. A correction to either deviation's text is made by addendum before Step 0; the test itself does not change |
| D18 | Bibliography of the Jobson–Korkie column | both references are in the bibliography, checked against their records on 2026-11-29; §7.2 and v2 cite them, and §7.2 names Ledoit and Wolf (2008) §2 as the source of the formula |
| D19 | The planning script's input | `run_inventory.tsv` committed in `prereg-observations/` as a labelled derivative of the §5.2 blobs |
| D20 | Tolerances | the size-test band [0.03, 0.08] and the 3-Monte-Carlo-SE reproduction tolerance stand; they may be changed only by an addendum before Step 0 |

Stated as limits, not closed by any decision: the fragile known readings (the
C Sharpe ✗ of "DDPG highest" rests on a Holm-adjusted p of 0.0492; C's TD3
drawdown ◐ rests on equal means at four decimals; B's DDPG "inside" rests on p
0.0263), which no planned run supersedes; the PI's
assumptions (threat 13); and two CI facts that the code PR's first CI run
settles: whether numpy 2.5.3 installs on Python 3.10, and whether
`pip install -e . --no-deps` after the lock leaves the lock's versions in
place.

## 17. Schedule

| Date | Step |
| --- | --- |
| 2026-11-29 | this file is registered: it merges in its own docs-only pull request, with the observation files of §5.4 |
| 2026-12-07 → 12-18 | the A0 code pull request; the A0 run and its repeat in a second fresh checkout (Step 11); the outputs pull request (§1, "Order") |
| 2026-12-21 → 2027-01-02 | v2's A0 placeholders filled from the outputs |
| by 2027-01-04 | v2 posts, once A0's outputs are in and arXiv's written answer has arrived |

The dates after 2026-11-29 are the proposals of `.plan/paper-v2.md`
(Timeline). On 2026-11-29 the owner decided that nothing further waits
before this file's merge or v2's posting (`.plan/decisions.md`). If anyone
points to an error in this file, in A0's code or outputs, or in v2, it is
fixed, recorded with the date and credited before v2 posts
(`.plan/lab-protocol.md`, Authors); an error in this file is fixed by a
dated addendum (§11.3).

## 18. Placeholders

Open when this file merges:

| Placeholder | Filled by | When |
| --- | --- | --- |
| [A0-REG] | the `main` commit that merges this file, which the file cannot state; v2 and the outputs pull request's message (§1, "Order") cite it | when this file merges |
| [A0-CODE] | the `main` commit of the A0 code PR | when the code PR merges (proposed 2026-12-07 → 12-18) |
| [A0-OUT] | the commit of the outputs PR (§1, "Order") | when the outputs PR merges (proposed by 2026-12-18) |
| [CHECK:v1-cells] | the date and output of `check_v1_cells.py` | with the code PR |
| [A0:T7], [A0:T7-MDE] | A0.5: the primary bootstrap's SE per cell and the 80%-power detectable edges in setup B, from `summary.json`; they replace the planning values of §9 | the A0 run |
| [A0:F1N-min-p], [A0:F1N-holm-count] | A0.4: the smallest primary p of F-1N, and the number of Holm rejections out of 15 | the A0 run |
| [A0:T9] | A0.7: Sharpe and maximum drawdown of 1/N and of the 100-share basket at 2021 levels; cumulative return and maximum drawdown of the one-pass DDPG (`history.json`) | the A0 run |
| [A0:T10] | A0.6: the DSR grid at N = 4, 21 and 46, the break-even N and the PSR against 1.1049 | the A0 run |
| [OWNER:D11] | the owner's ruling on per-ticker cap values (whiteboard row 24) | before the code PR |

Also open: whiteboard rows 6, 17 and 18, on which defaults 5 to 7 of the
decisions table rest. Rows 17 and 18 decide where the cited parts of the
private notes are published and whether R7's December work counts against the
report cap; neither changes an analysis of §7. Row 6 cannot change A0's
estimand once this file merges (D16). `.gitignore` excludes `*.log`, so the
outputs pull request adds `run.log` (§11.3) explicitly.

The v2 draft (`docs/paper/main.tex`) uses the same names for the values this
file produces. Its unnamed [A0] table cells (its reference points,
deflated-Sharpe and against-1/N tables) are filled from A0.7, A0.6 and A0.4,
as its change list (`docs/paper/CHANGES.md`) says.

---

## Sources

Repository records, at `e965b20` unless stated: the §5.1 files; the §5.2 git
objects; `.plan/lab-protocol.md`; `rl/bench/scoring.py`;
`rl/bench/leaderboard.py`; `rl/trade/metrics.py`;
`reports/r0-wang-zhang-2026/evidence/analyze.py`;
`reports/r1-finrl-ensemble/evidence/l2.py`; `.github/workflows/tests.yml`;
`requirements.txt`; `pytest.ini`. None of them changed between `e965b20` and
`38b434e`. Hashes and blob ids re-checked on 2026-11-23 and on 2026-11-29.

Observations committed with this file (§5.4): `a0_planning.out`,
`session_sharpes.out`, `spec_checks.out`, `dsr_floor.out`,
`run_inventory.tsv`, `registration_checks.out` (blocks C1–C9, 2026-11-23),
each output as regenerated on 2026-11-29.

Other sources are the private notes, which are not in the repository; "private
notes" below means them.

| Where | Numbers | Source |
| --- | --- | --- |
| Summary | [5.258, 55.974], 0.46 pp, 0.0263, 0.33 pp, 4.120 sd, 2.99 sd | K3, K19, K26; `spec_checks.out` block "power of the PI rule" |
| §1 | six sessions plus an 80-step trial, nine rolling sessions | `run_inventory.tsv`; private notes |
| §3.1 | K1 | private notes |
| §3.1 | K6 | private notes |
| §3.1 | K7 | private notes; `registration_checks.out` C4 (0.132934 = 266/2001; 0.118144 = 2363/20001) |
| §3.1 | K8 | private notes; `registration_checks.out` C3 (z 1.0331 at ddof 1, 1.0341 at ddof 0) |
| §3.1 | K10 | `spec_checks.out`, block "Friedman test" (Sharpe ranks); `registration_checks.out` C1 (both rankings: χ² 11.68 / 8.96 / 5.28 and 11.52 / 8.16 / 5.12) |
| §3.1 | K11 | private notes |
| §3.1 | K13 | private notes |
| §3.1 | K14 | private notes; `registration_checks.out` C5 (23 distinct blobs over the two paths; seven with 29.823%, all −27.696%) |
| §3.1 | K15, K16 | private notes; blobs of §5.2; `registration_checks.out` C8 |
| §3.1 | K17 | private notes; `848a611` cell 52; `registration_checks.out` C7 |
| §5.2, §5.6 | the 80-step SAC trial at `aff8a54`, cells 55, 65, 74; 13.606%, 0.65, −32.546% | private notes; `registration_checks.out` C9 |
| §5.5 | seed 0 best for every agent in A; 06:55:27–07:53:51 UTC | `registration_checks.out` C2; the `created` fields of `leaderboard/historical/paper-2021/*.json` |
| §8.5 | DDPG seed 0 in A, Sharpe 1.4252 | `summary.json`, `per_setup.share-rule.ddpg.sharpe.values`; `registration_checks.out` C2 |
| §3.1 | K27 | private notes; `spec_checks.out`, block "C-61 arithmetic" |
| §3.2 | U1–U8 reasoning: 0.1139; seed means 15.99–25.10%, 29.66%, 38.52%, 30.62% | private notes; `summary.json` |
| §4, §5.5 | 505/504 and 506/505 values; A/B identity through 2019-01-16; 4.99e-5; `68c03c7`; `1d6537…544f`, 105,680 rows; NaN moments; 1.27, 1.01, 31.534%; 50000 and 0.001 | private notes; NaN moments also `registration_checks.out` C7 |
| §6 | 252/505 with the leading NaN; 0.04–0.14 pp | private notes; K26 |
| §7.1 | 2.7764451052, 3.1824463053, 3.0414, 3.5581, 0.1667 | `a0_planning.out` block "P2 seed-level multipliers" |
| §7.2 | 0.003333, 0.00041, 12.2%, 39%; 36.76, 37.6 | `spec_checks.out` block "Holm bars"; `a0_planning.out` blocks "P1 Monte Carlo SE" and "P6b prototype timing" |
| §7.2, delta-method column | its form, after their §3.1; Remark 3.1 on Opdyke (2007) | Ledoit and Wolf (2008): §3.1 as in the last row; Remark 3.1 as numbered and printed in the journal version, p. 853, read on 2026-11-29 |
| §7.3 | 2.4865, 3.5547 | `spec_checks.out` block "Holm bars" |
| §7.4 | 0.821682, 1.094789, 1.384265, 1.368851, 1.326743; 1.37, 1.33; 0.061, 0.016, 0.223; 21, 23, 26, 2, 46, 49 | `2c4428f:rl_portfolio_trading.ipynb` cell 51 and `848a611` cells 51, 61–62 (`registration_checks.out` C6); `dsr_floor.out`; `run_inventory.tsv`; `a0_planning.out` block "P5 trial counts" |
| §9 | the planning table; 0.345–0.524, 0.86–1.30, 0.095–0.168, 0.24–0.42; 2.7131 | `a0_planning.out` block "P3 paired SE"; `spec_checks.out` blocks "Holm bars", "power against v1's implied edge" and "MDE80 at Holm's first bar" |
| §9 | 0.557, 4.120, 4.758, 3.303, 3.027, 0.542; 24.1, 34.4, 22.2 pp; 17.8, 25.4, 16.4 pp; 0.77, 0.72, 0.69; 0.57, 0.53, 0.51 | `spec_checks.out` blocks "power of the PI rule" and "power of the PI rule at DDPG's excess in setup B"; `a0_planning.out` block "P2 seed-level multipliers" (4.120 sd × the seed sds) |
| §10.3 | 0.132934 = 266/2001; z 1.033, p 0.1508; 0.019896 | K7, K8, K10 |
| §12 | 0.15–0.18 s, 0.16 s, 0.18 s, 0.154 s, 0.30–0.36 s, 0.30–0.32 s; call counts and times | `a0_planning.out` blocks "P6 timing" and "P6b prototype timing" (0.16 s; 0.30–0.32 s); private notes (0.18 s and 0.31–0.36 s from the first run of 2026-11-22; 0.154 s) |
| §16, D11 | $153,913, $13,541.98, $335,358.52, 45.9% | private notes |
| §16 | 0.0492, t +0.00, 0.0263 | K19, K21 |
| §3.2 (U1); §15, deviations 7 and 8; §16, D17 | Ledoit and Wolf's block choice, estimators of Ψ, interval and p-value: their §3.1, §3.2.1, §3.2.2, Algorithm 3.1, Remarks 3.2 and 3.3, equations (5) to (9), §4.1, §4.3 and §5 | Ledoit and Wolf (2008), read in full in its working-paper version: University of Zurich, Institute for Empirical Research in Economics, Working Paper No. 320, January 2008. Section, algorithm, remark, equation and footnote numbers are that version's. The journal version, *Journal of Empirical Finance* 15(5), 850–859, compared on 2026-11-29, has the same cited passages; it numbers §4.3 as §5, §5 as §6 and footnote 6 as footnote 8 |
