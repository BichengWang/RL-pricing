# Changes from arXiv:2609.31870v1 to the draft of v2

The manuscript corrects [arXiv:2609.31870v1](https://arxiv.org/abs/2609.31870v1).
It traces the 2021 results, separates corrections from reanalysis, and lists
the status of every v1 claim. The sole-author revision has not been posted to
arXiv. The public evidence is R7 (`r7-wang-zhang-retest`).

## Decisions recorded and choices assumed

Rows 13–16 were decided on 2026-11-29; rows 19–22 are moot. Rows 17, 18 and
24 were decided on 2026-12-01. Row 23 and the arXiv byline process remain open.

| Decision | Status and the option the draft uses | Where it shows in the draft |
| --- | --- | --- |
| WHITEBOARD row 13, scope | decided 2026-11-29: v2 only, on existing evidence, with no new runs, as the plan words P2.6. Forward retraining and the other claims R0 did not test stay untested, and v2 says so | whole draft; "What this version changes" box; Sections 1, 7 and 11 and Appendix A mark those claims untested in this version |
| Row 14, report id | decided 2026-11-29: `r7-wang-zhang-retest` (R7), which holds only A0: its registration, its code and its outputs. R0's verdicts, `preregistration.md` and `claims.json` untouched. P3.3's "Reports R6 and R7 from scored nominations" become R8 and R9 | Section 5 (A0's registration, `reports/r7-wang-zhang-retest/preregistration.md`); `reports/r7-wang-zhang-retest/...` paths in Appendices I and K |
| Row 15, title | decided 2026-11-29: *Deep Reinforcement Learning for Equity Trading: Corrections and a Multi-Seed Re-Examination* | title, PDF metadata |
| Row 16, notice | decided 2026-11-29: no further wait before the A0 registration merges under the report's id and v2 posts | the order of the steps left to the owner (`README.md`); no sentence of `main.tex` depends on it |
| Row 17 | keep the private research notes private; cite independently checkable public evidence | manuscript and R7 |
| Row 18 | R7 is a December exception to the monthly cap; no new fits or backtests | R7 |
| Rows 19 to 22 | moot under row 13, which drops the runs they concern. What remains: the point-in-time universe stays open and is named as open (row 19); the forecast rule is not re-tested, its comparative claims and v1's second contribution are withdrawn, and its rows and Table 3 are kept as relabelled records (row 20); whiteboard row 8 stands as it was (row 22) | Section 9 and claim C-95 (universe); Section 8, a status paragraph (forecast rule). Since 2026-12-06 its rows and the relabelled Table 3 are kept in this file ("Forecast rule records moved from the paper") and in R7's records |
| Row 23, still open | (b) keep cs.LG, add q-fin.TR, ask to drop cs.MA, CC BY 4.0 for v2 | metadata of the submission only (below) |
| Row 24 | report only the registered AMZN, NVDA and basket-level cap examples; omit the other per-ticker ratios and values | Section 5, Appendices E and I |
| Row 6, still open | the seed-averaged series for tests against 1/N, the per-seed estimand as a column | Section 5; Table 11 |
| Drafting choice | full disclosure of the 2021 run history, including the 2021 README line, without a condition | Section 2.1, Figure 2, Appendix C (Table 5) |
| Drafting choice | v1's Table 1 replaced by a schema | Table 8 |
| Drafting choice | R0 restated as post hoc distributions with both readings of 55.51%; C-05, C-69, C-81, C-89 "withdrawn", not "refuted" | Sections 2.1, 6; Appendix A |
| Drafting choice | the 2021 notebooks cited by commit `2c4428f` (deleted from `main` in `0feaad7`) | Section 3, Appendices D and K |
| Drafting choice | cite the public CS230 report linked from the 2021 README, verified against its recorded hash | Section 3 and bibliography |
| Drafting choice | alpha in both conventions, labelled | Section 3 (metrics), Appendix F |
| Drafting choice | one rulebook; for A0's readings, the prediction-interval rule at five seeds with the conjoint "above", the lab symbol beside | Section 5; Tables 12 and 13 |
| Authorship | credit both original authors; no institutional affiliation claimed for this revision and no unsupported allocation of the v1 rewrite | author note and contributions; arXiv submission needs written guidance |
| A0 registration, §16: D3, D4, D6, D8, D11, D12 | B as headline setup; PI rule; studentised circular block bootstrap as primary; DSR with normal moments, V = max(V, 1/T), markers 4, 21, 46; AMZN, NVDA and basket totals only for the cap; the README line in Appendix C | Sections 5 and 6; Tables 10 (cap), 5, 6, 11 |
| Page budget | main text (Sections 1–11) in eight pages; the full corrections table, the run history, the 2021 setup and trace, design details, R0 in full, the extended discussion and the full related work in Appendices A–K. Paragraphs shortened in the main text keep their v2 wording in the appendix: contribution, forecast rule, records, tests against 1/N, retraining | whole draft |

Not relied on: the venue; no sentence of the draft depends on it.

Choices made in drafting, not taken from a decision row:

- The deviation cases of Lakens (2024) are taken from its abstract; the case
  given to each deviation in Appendix H is the draft's own reading.
- The cap's dollar value is a table (Table 10), not a figure.
- The [original course report](https://drive.google.com/file/d/1-ogSAAA5L0sdy1iLt8HQKwV2kcN1UuCc/view)
  is linked from the 2021 README at `2c4428f`. Its verified SHA-256 is
  `1169ac41624b1e0cf35dbdf2302c5f8aea202cadc5a88b630667243e2786f18b`.
- `\pdfoutput=1` is guarded so that the source builds with tectonic (XeTeX),
  as v1's source does not; pdfLaTeX on arXiv still sees it in line 1.

## arXiv Comments line

> v2 withdraws the 55.51% annual return as an out-of-sample result and corrects retrained DDPG maximum drawdown from -33.52% to -27.70%. It traces the 2021 records and adds a post hoc multi-seed re-examination. Forward retraining is not re-tested. This revision is by Bicheng Wang; Bicheng Wang and Xinyi Zhang co-authored the original study.


Metadata (row 23, still open; recommended option b, subject to arXiv's written
answer): primary cs.LG; add q-fin.TR; ask to drop cs.MA; licence CC BY 4.0 for
v2.

## What changes, by part of the paper

| Part | v1 | This draft |
| --- | --- | --- |
| Title | "... Benchmarking Actor-Critic Methods with Forward Retraining" | "... Corrections and a Multi-Seed Re-Examination" |
| Authors | Wang, Zhang (Stanford) | proposed revision by B. Wang, with both original authors credited; replacement requires arXiv's written guidance |
| Author contributions | 2021 split of the models | both original authors credited; responsibility for this revision stated separately |
| Date | "June 8, 2021" | v1 posting date; original course report identified separately |
| Abstract | DDPG headline, ranking, retraining effects, trade-off | withdrawal, drawdown erratum, instrument and costs, post hoc evidence and limits |
| Front matter | none | "What this version changes" box; competing-interests statement naming the lab; evidence map (Figure 1) and a box of terms in Section 1 |
| Sections | 1 Introduction, 2 Related Work, 3 Data, 4 Methods, 5 Results, 6 Conclusion | 1 Introduction, 2 Corrections, 3 Provenance, 4 Related work, 5 Design and statistics, 6 R0 post hoc, 7 Retraining (untested), 8 Forecast rule (status paragraph), 9 Universe, 10 Limitations, 11 Changes; Appendices A–K |
| Table 1 | five raw Yahoo rows | schema (Table 8) |
| Table 2 | processed-data sample | indicator list (Table 8) |
| Table 3 | nine LSTM rows, bolded | relabelled record, ten rows (`lstm_8` added), no bolding; kept in this file since 2026-12-06, not in the paper; Section 8 gives its status |
| Table 4 | twelve rows, bolded, "S&P 500" | notebook trace of the ten DRL rows, one corrected drawdown and one separate precision discrepancy (Table 7); the two LSTM rows, whose cells match, are kept in this file since 2026-12-06 |
| 2021 reference portfolios | not reported | endpoint returns; no Sharpe or drawdown where daily values are unavailable |
| Fig. 1 | overview | DRL path corrected, with the training and trading periods added (Figure 4); the forecast-rule path omitted since 2026-12-06 |
| New tables | – | main text: corrections in short (1). Appendices: claim table (2), claim ledger (3; the 35 forecast-rule claims share one row), corrections in full (4), run history and trial ledger (5), DSR (6), trace (7), schema (8), setups (9), cap (10), tests against 1/N (11), R0 annual return and Sharpe (12, 13), power (14), reference points (15), registration status (16) |
| New figures | – | main text: evidence map (1), 2021 sessions against R0 B (2), provenance timeline (3), per-seed results with prediction intervals (5), Sharpe differences against 1/N and retraining differences against two-run intervals (6a, 6b). Appendices: claims by status and origin (7), seed-averaged equity (8) |
| New equations | – | environment and metrics (1, 2), prediction interval, predictive *p* and Holm (3, 4), bootstrap test (5); in Appendix E, detectable effect and power (6), PSR, DSR and minimum track record (7–9) |
| References | 23 | corrected and expanded, including the public 2021 course report |


## Claim-by-claim change list

Ids are those of the claim ledger (C-01 to C-95; C-40 to C-48 are the nine
rows of v1's Table 3). Origin: 2021, present in the CS230 report of
2021-06-04; 2026, first written in the repository PDF of 2026-09-24 or in v1;
n.t., not traced.

| Id | v1 claim (short) | v1 location | Origin | Status in v2 | Basis |
|---|---|---|---|---|---|
| C-01 | Five SB3 actor-critic agents compared with a forecasting baseline | Abstract | n.t. | reworded | the baseline is an LSTM rule trading SPY alone, λ = 1, 2, no fees |
| C-02 | Data: 20 stocks, 2000–2020, indicators, log min–max scaling | Abstract | n.t. | description corrected | scaling only in the LSTM (range 0.2–0.8, fitted on 2000–2020); the DRL state is raw |
| C-03 | Train 2000–2018, test 2019–2020 | Abstract | n.t. | kept | 4,779 / 505 sessions, split 2019-01-01; LSTM rows 504 sessions |
| C-04 | Each agent trained once and with forward retraining | Abstract | n.t. | kept as a description; comparison untested | two yearly slices, expanding window, fresh model per slice, slice 2 starts in cash |
| C-05 | DDPG highest annual return 55.5%, Sharpe 1.38, alpha 0.22 | Abstract | 2026 | withdrawn | obtained after earlier configurations were scored on the test window; not reached under R0's settings (Sec. 2.1); Sharpe inconclusive; alpha compounded against SPY, untested |
| C-06 | DDPG highest beta, 1.24 | Abstract | 2026 | untested | R0's betas are against 1/N |
| C-07 | TD3 and SAC better risk–return balance: Sharpe 1.37 / 1.33, drawdowns about 25% | Abstract | 2026 | ranking withdrawn; levels inconclusive | DDPG's Sharpe is higher in v1's own table; order not determined by five seeds (Sec. 6) |
| C-08 | Retraining improves A2C, PPO, SAC; TD3 unchanged; DDPG 55.5 → 29.8 | Abstract | 2026 | untested | single runs; buffers differ; half of each retrained row is a second unseeded fit (Sec. 7) |
| C-09 | ...consistent with TD3's robustness to hyperparameters | Abstract | 2026 | untested | no sweep; R0's TD3 seed sd above DDPG's |
| C-10 | LSTM smallest drawdown (9.6%) and lowest beta (0.31) | Abstract | 2026 | withdrawn | a part-time SPY position without fees |
| C-11 | Trade-off: DRL return against forecast-driven low risk | Abstract | 2026 | withdrawn | confounded: SPY without fees against 20 stocks at 0.1% |
| C-12 | Constructed dataset with indicators and log scaling | Sec. 1 | n.t. | description corrected | as C-02; the vendor rows are not redistributed |
| C-13 | MAPE gives the lowest validation error | Sec. 1 | n.t. | withdrawn | "MAPE" row is batch 32; log-cosh beats the batch-128 Baseline; `lstm_7` beats both; random 10% validation |
| C-14 | Five agents, once and retrained, against the LSTM on 2019–2020 | Sec. 1 | n.t. | kept as a description | as C-04 |
| C-15 | Fig. 1 (2 LSTM + 1 dense; long if p̂ ≥ p; S&P 500; both trained on 2000–2018) | Fig. 1 | n.t. | description corrected | benchmark SPY; DRL path redrawn (Fig. 4); forecast path: two dense layers, strict >, scaler fitted through 2020 (Table 1, item 13) |
| C-16 | The 20 largest-capitalisation S&P 500 constituents | Sec. 3 | 2021 | description corrected | list fixed 2021-05-16, after the test window; rule applied unrecorded (Sec. 9) |
| C-17 | They are a large share of the index's capitalisation | Sec. 3 | 2021, softened 2026 | dropped | no capitalisation data; 2021 wording "90%" |
| C-18 | Post-2000 listings excluded | Sec. 3 | n.t. | kept | FB, GOOGL, GOOG, TSLA, V, MA, PYPL replaced |
| C-19 | Yahoo Finance API | Sec. 3 | n.t. | kept | `yf.download` |
| C-20 | 105,680 rows = 20 × 5,284 | Sec. 3 | n.t. | kept | "(105680, 8)" in the stored output |
| C-21 | About a 90/10 split | Sec. 3 | n.t. | kept | 4,779 / 5,284 = 0.904 |
| C-22 | Table 1 caption: close outside the unadjusted low–high range | Tab. 1 | n.t. | description corrected | open, high and low are split-adjusted, not dividend-adjusted |
| C-23 | Table 1 cells | Tab. 1 | n.t. | kept; replaced by a schema | stored identically in every 2021 version; vendor prices not redistributed |
| C-24 | "We first check for missing data" | Sec. 3 | n.t. | description corrected | drop missing rows; fill the grid with 0; back-fill warm-up rows across tickers |
| C-25 | Seven trend-following indicators | Sec. 3.1 | n.t. | reworded | the 14 columns match; RSI and CCI are oscillators |
| C-26 | Table 2, "processed dataset" | Tab. 2 | n.t. | replaced by the indicator list | day-0 values back-filled across tickers, unscaled |
| C-27 | The U.S. market grew roughly exponentially | Sec. 3.2 | n.t. | dropped | uncited and qualitative |
| C-28 | Log min–max scaling helps a shallow network | Sec. 3.2 | n.t. | untested | no ablation |
| C-29 | "Single-stock" trading strategy | Sec. 4 | 2021 | description corrected | the instrument is the SPY ETF |
| C-30 | MSE weights the second error (20/0.1)² = 40,000 times more | Sec. 4.1.1 | n.t. | reworded | arithmetic right; the network's target is a log-scaled price, so the argument does not apply to it |
| C-31 | Compared MSE, MAPE, MSLE, Huber, log-cosh | Sec. 4.1.1 | n.t. | reworded | MSLE only in earlier searches, not in Table 3 |
| C-32 | MAPE showed less skew as prices rose | Sec. 4.1.1 | n.t. | dropped | no metric recorded |
| C-33 | MAPE gradient inversely proportional to the price | Sec. 4.1.1 | n.t. | kept | the derivation is correct |
| C-34 | Two LSTM layers and one dense layer most stable; bidirectional explored | Sec. 4.1.2 | n.t. | description corrected | Dense(32) + Dense(1); no bidirectional or GRU code in any 2021 commit |
| C-35 | Too many parameters overfit | Sec. 4.1.2 | n.t. | description corrected | "More units" worse on training too (1.074033 against 1.052367) |
| C-36 | Dropout added cost without improving metrics | Sec. 4.1.2 | n.t. | reworded | worse on all seven metrics; no cost recorded |
| C-37 | Training on all stocks works (Baseline against Single ticker) | Sec. 4.1.2 | n.t. | reworded | Single is SPY only; "all" is 21 tickers including SPY; validation sets differ |
| C-38 | Optional per-stock fine-tuning | Sec. 4.1.2 | n.t. | dropped | commented out, never run |
| C-39 | Table 3 caption | Tab. 3 | 2026 | relabelled | row definitions added; "MAPE" is batch 32 (Table 3 relabelled, in "Forecast rule records moved from the paper" below) |
| C-40 | Table 3, Baseline row | Tab. 3 | 2021 | record | `lstm_0`; cells match |
| C-41 | Table 3, Dropout row | Tab. 3 | 2021 | record | `lstm_1`; cells match |
| C-42 | Table 3, MSE row | Tab. 3 | 2021 | record | `lstm_2`; cells match |
| C-43 | Table 3, Huber row | Tab. 3 | 2021 | record | `lstm_3`; cells match |
| C-44 | Table 3, Log-cosh row | Tab. 3 | 2021 | record | `lstm_4`; cells match |
| C-45 | Table 3, MAPE row | Tab. 3 | 2021 | record | `lstm_5` (batch 32); cells match |
| C-46 | Table 3, Single ticker row | Tab. 3 | 2021 | record | `lstm_6` (SPY); cells match |
| C-47 | Table 3, Fewer units row | Tab. 3 | 2021 | record | `lstm_7`; cells match |
| C-48 | Table 3, More units row | Tab. 3 | 2021 | record | `lstm_9`; cells match; `lstm_8` added |
| C-49 | Rule: long if p̂ ≥ p | Sec. 4.1.3 | 2021 | description corrected | strict >; the 2021 report also says "higher or equal" |
| C-50 | A leveraged variant (λ > 1) evaluated | Sec. 4.1.3 | n.t. | kept | λ = 2, daily, no borrowing cost or fees |
| C-51 | Action a ∈ {−k, …, k} | Sec. 4.2.1 | n.t. | kept; k and its dollar value stated | k = 100; the cap's dollar value depends on the price level (Sec. 5; cap table, App. E) |
| C-52 | Reward v′ − v | Sec. 4.2.1 | n.t. | kept | scaled by 10⁻⁶ |
| C-53 | State [b, p, h, x], 14 indicators | Sec. 4.2.1 | n.t. | kept | 321 raw numbers |
| C-54 | PPO is sample-efficient | Sec. 4.2.2 | n.t. | dropped | general and uncited |
| C-55 | A2C's one-step advantage r + γV(s′) − V(s) | Sec. 4.2.2 | n.t. | description corrected | generalised advantage with λ = 1 over five steps in the pinned library |
| C-56 | DDPG builds on Stable-Baselines3 | Sec. 4.2.2 | n.t. | kept; FinRL cited | all five agents ran through a FinRL 0.3.0 copy |
| C-57 | DDPG brittle to hyperparameters | Sec. 4.2.2 | n.t. | untested | configurations changed together with unseeded runs |
| C-58 | TD3 and SAC descriptions | Sec. 4.2.2 | n.t. | kept | textbook |
| C-59 | Walk-forward; the model never sees its slice | Sec. 4.2.3 | 2026 (clause) | kept; slice length stated | one-year slices, fresh model each |
| C-60 | Benchmark: the S&P 500 index | Sec. 5.1 | n.t. | description corrected | SPY ETF, Yahoo adjusted close |
| C-61 | Alpha and beta from a regression on the benchmark | Sec. 5.1 | n.t. | kept; convention stated | daily intercept compounded, (1+α_d)^252 − 1, zero rate, against SPY |
| C-62 | Table 4 caption and bold cells | Tab. 4 | 2026 | kept as a record; bolding removed | the 2021 report's caption has no benchmark and bolds nothing |
| C-63 | LSTM row | Tab. 4 | 2021 | record | SPY only, λ = 1, no fees, 504 sessions |
| C-64 | LSTM (leveraged) row | Tab. 4 | 2021 | record | λ = 2 |
| C-65 | A2C row (Sharpe 0.82) | Tab. 4 | 2021 | inconclusive (post hoc) | inside the interval in A and B, below in C; below every seed mean |
| C-66 | A2C (retrained) row | Tab. 4 | 2021 | untested | – |
| C-67 | PPO row | Tab. 4 | 2021 | inconclusive (post hoc) | Sharpe inside in every setup; annual return above in C |
| C-68 | PPO (retrained) row | Tab. 4 | 2021 | untested | – |
| C-69 | DDPG row (55.51%, 142.26%, 1.38) | Tab. 4 | 2021 | withdrawn | as C-05 |
| C-70 | DDPG (retrained) row | Tab. 4 | 2021 | corrected (drawdown -27.70%); other cells untested | stored −27.696%, Calmar 1.08; copy error in the 2021 report |
| C-71 | TD3 row | Tab. 4 | 2021 | inconclusive (post hoc) | inside in A and B; annual return and Sharpe above in C |
| C-72 | TD3 (retrained) row | Tab. 4 | 2021 | untested | – |
| C-73 | SAC row | Tab. 4 | 2021 | inconclusive (post hoc) | annual return above in A (not after adjustment), inside in B (38.52 ± 7.00 against 38.95) |
| C-74 | SAC (retrained) row | Tab. 4 | 2021 | untested | – |
| C-75 | LSTM has the lowest annual return | Sec. 5.2 | 2026 | withdrawn | different instrument and costs; the 2021 report called the return "middle" |
| C-76 | LSTM Sharpe in the middle of the range | Sec. 5.2 | 2021 | withdrawn | as C-75 |
| C-77 | LSTM smallest drawdown and lowest beta | Sec. 5.2 | 2026 | withdrawn | as C-75 |
| C-78 | Leverage doubles return, drawdown, alpha, beta; Sharpe unchanged | Sec. 5.2 | 2026 | kept; assumption stated | daily 2×, zero rate, no financing; the worst drawdown lasted one session |
| C-79 | Leveraged alpha 0.20, second to DDPG; beta 0.61 below every DRL agent | Sec. 5.2 | 2026 | ranking withdrawn; values untested against the index | compounded alpha against SPY |
| C-80 | LSTM interpretable and combinable | Sec. 5.2 | 2021 | dropped | speculative |
| C-81 | DDPG highest annual, cumulative, Sharpe, alpha | Sec. 5.2 | 2026 | withdrawn | as C-05 |
| C-82 | DDPG highest beta; one of the deepest drawdowns | Sec. 5.2 | 2026 | beta untested; drawdown kept | −33.516%, second deepest after the C-70 correction |
| C-83 | TD3 and SAC better balance (Sharpe, drawdown) | Sec. 5.2 | 2026 | ranking withdrawn; levels inconclusive | as C-07 |
| C-84 | Retraining differences for A2C, PPO, SAC, TD3, DDPG | Sec. 5.2 | 2021 | untested | as C-08 |
| C-85 | DDPG hard to tune per window; explains the gap | Sec. 5.2 | 2021, 2026 | withdrawn | one DDPG configuration in both slices; the buffer change after test results (corrections table, Sec. 2); "tuned" is from 2021, "individually" from 2026 |
| C-86 | TD3 stabilised training, less dependent on hyperparameters | Sec. 5.2 | 2021 | untested | no sweep |
| C-87 | TD3 nearly identical with and without retraining | Sec. 5.2 | 2026 (2021: an improvement) | untested; wording corrected | annual -0.11 pp, Sharpe -0.10, drawdown -3.44 pp, beta +0.22 |
| C-88 | MAPE the most effective loss | Sec. 6 | 2026 | withdrawn | as C-13 |
| C-89 | DRL returns highest, led by DDPG's 55.51% | Sec. 6 | 2026 | withdrawn | as C-05; 1/N 28.52% and SPY 24.49% a year before costs |
| C-90 | LSTM smallest drawdown and market exposure | Sec. 6 | 2026 | withdrawn | as C-75 |
| C-91 | TD3: strong risk-adjusted results, stable across schemes | Sec. 6 | 2026 | untested | as C-86, C-87 |
| C-92 | Limitation: survivorship bias | Sec. 6 | 2026 | kept; understated | the list was fixed after the test window |
| C-93 | Limitation: two-year test window | Sec. 6 | 2026 | kept | Sharpe SE about 0.69–0.71 on 505 sessions; v1's implied edges are below the detectable edge (Sec. 6; power table, App. F) |
| C-94 | Limitation: seed sensitivity, no variability reported | Sec. 6 | 2026 | kept | R0's seed sd of annual return 2.47–12.27 pp; v1's retraining differences inside two-run intervals (Sec. 7) |
| C-95 | Future work: point-in-time universe, longer walk-forward, multiple seeds | Sec. 6 | 2026 | partly addressed | seeds: R0, post hoc; walk-forward and universe: open |

In this list, "v1 location" is v1's own section, table or figure; in the
Basis column, Sec., Fig. and Table refer to this draft.

Counts by status (95 claims; a claim with a mixed status is counted by its
first part):

| Status | Count | Claims |
| --- | --- | --- |
| withdrawn | 13 | C-05, C-10, C-11, C-13, C-69, C-75, C-76, C-77, C-81, C-85, C-88, C-89, C-90 |
| ranking withdrawn; levels inconclusive or untested | 3 | C-07, C-79, C-83 |
| corrected (erratum) | 1 | C-70 |
| description corrected | 12 | C-02, C-12, C-15, C-16, C-22, C-24, C-29, C-34, C-35, C-49, C-55, C-60 |
| reworded | 6 | C-01, C-25, C-30, C-31, C-36, C-37 |
| kept as a record, relabelled, or replaced by a schema or list | 14 | C-23, C-26, C-39 to C-48, C-63, C-64 |
| kept (C-04 as a description only) | 21 | C-03, C-04, C-14, C-18 to C-21, C-33, C-50 to C-53, C-56, C-58, C-59, C-61, C-62, C-78, C-92 to C-94 |
| dropped | 6 | C-17, C-27, C-32, C-38, C-54, C-80 |
| inconclusive (post hoc) | 4 | C-65, C-67, C-71, C-73 |
| untested (C-82: beta only) | 14 | C-06, C-08, C-09, C-28, C-57, C-66, C-68, C-72, C-74, C-82, C-84, C-86, C-87, C-91 |
| partly addressed | 1 | C-95 |

Origin: 28 claims from 2021, 24 first written in 2026, 4 mixed (C-17, C-59,
C-85, C-87) and 39 not traced. The headline claims (C-05, C-69, C-81, C-89)
read "withdrawn (obtained after earlier configurations were scored on the test
window; not reached under R0's settings)"; the drawdown erratum (C-70) reads
"corrected"; every retraining claim reads "untested", except C-85, which is
withdrawn.

## Forecast rule records moved from the paper

2026-12-06: the LSTM material was reduced to a status paragraph (Section 8)
and moved to this file and R7's records
([`v1_cells.json`](../../reports/r7-wang-zhang-retest/evidence/a0/v1_cells.json)
for v1's printed cells,
[`history.json`](../../reports/r7-wang-zhang-retest/evidence/a0/history.json)
for the stored values); no claim status changed.

**The rule.** The forecaster was trained on 21 tickers (the 20 stocks and
SPY) and traded SPY alone: long SPY for the next session if the predicted
price was strictly above the current one, otherwise in cash, at leverage
λ = 1 and λ = 2, with no fees and no financing cost, over 504 sessions
(2020-12-31 is excluded). Its inputs were 12 price columns, logged, then
min–max scaled to [0.2, 0.8] per ticker on 2000–2020, test years included.
The network was LSTM(256) → LSTM(256) → Dense(32) → Dense(1) (Hochreiter and
Schmidhuber, 1997, *Neural Computation* 9(8):1735–1780,
doi:10.1162/neco.1997.9.8.1735), trained with Adam for 20 epochs on 90-day
windows; the traded model used the MAPE loss at batch 32. v1 cited Moghar and
Hamiche (2020, *Procedia Computer Science* 170:1168–1173,
doi:10.1016/j.procs.2020.03.049) for LSTM design in stock prediction; its
forecaster followed a public notebook (F. Sayah, "Stock Market Analysis +
Prediction using LSTM", Kaggle notebook,
<https://www.kaggle.com/faressayah/stock-market-analysis-prediction-using-lstm>,
accessed 2026-11-29). Source: `git show e2c342b:LSTM_prediction.ipynb`.

**What is withdrawn.** The comparative claims are withdrawn as confounded:
the LSTM rows hold SPY part of the time without fees, while the agents trade
20 stocks at 0.1% a side. That covers the trade-off of v1's abstract, "the
smallest maximum drawdown" and "the lowest beta", "the lowest annual return",
the mid-range Sharpe, and "second only to DDPG". That leverage doubles annual
return, drawdown, alpha and beta while leaving the Sharpe ratio unchanged
holds mechanically for daily 2× leverage at a zero rate with no financing
cost; the drawdown doubles exactly because the worst drawdown lasted one
session. The rule is not re-tested.

**v1's Table 4, the two LSTM rows, relabelled.** Printed by v1 and stored in
cells 69–70 at `e2c342b`. Alpha is compounded and beta is a regression slope,
both against SPY at a zero rate. All 12 cells match at v1's printed precision.

| Row | Annual | Cumulative | Sharpe | Max drawdown | Alpha | Beta |
| --- | --- | --- | --- | --- | --- | --- |
| LSTM rule on SPY, no fees, λ = 1 | 16.99% | 36.85% | 1.19 | −9.57% | 0.09 | 0.31 |
| stored | 16.985% | 36.854% | 1.19 | −9.568% | 0.09 | 0.31 |
| LSTM rule on SPY, no fees, λ = 2 | 34.25% | 80.22% | 1.19 | −19.14% | 0.20 | 0.61 |
| stored | 34.245% | 80.216% | 1.19 | −19.135% | 0.20 | 0.61 |

**v1's Table 3, relabelled.** Training and validation metrics of ten LSTM
configurations (one search, 20 epochs). Every configuration differs from
`lstm_0` only as stated. Metrics on scaled log prices; MSE columns ×10⁻⁶.
"Loss" is the training objective's value. Source: `ret_df`, cell 48 at
`e2c342b`; all 63 of v1's printed cells are equal. `lstm_8`'s row, omitted
from v1, is read from the same cell (configuration 256/256/64, MAPE,
batch 128); R7's `history.json` lists it as unmapped.

| Id | Configuration (v1 label) | Loss | MAE | MAPE | MSE | MAE val | MAPE val | MSE val |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `lstm_0` | 256/256/32, MAPE, batch 128 (Baseline) | 1.052367 | 0.004578 | 1.052367 | 38 | 0.004099 | 0.972073 | 32 |
| `lstm_1` | dropout 0.2 (Dropout) | 2.371855 | 0.011330 | 2.371855 | 271 | 0.007442 | 1.535101 | 95 |
| `lstm_2` | MSE loss (MSE) | 0.000336 | 0.006153 | 1.412530 | 336 | 0.004355 | 1.036787 | 38 |
| `lstm_3` | Huber loss (Huber) | 0.000098 | 0.005407 | 1.253396 | 196 | 0.004077 | 0.974119 | 35 |
| `lstm_4` | log-cosh loss (Log-cosh) | 0.000066 | 0.005286 | 1.226172 | 133 | 0.003798 | 0.898953 | 29 |
| `lstm_5` | batch 32 ("MAPE"; traded) | 0.935923 | 0.004015 | 0.935923 | 31 | 0.003789 | 0.888290 | 29 |
| `lstm_6` | SPY only (Single ticker) | 2.464035 | 0.010135 | 2.464035 | 172 | 0.010011 | 2.582896 | 145 |
| `lstm_7` | 128/128/32 (Fewer units) | 0.995828 | 0.004298 | 0.995828 | 35 | 0.003565 | 0.856291 | 27 |
| `lstm_8` | 256/256/64 (omitted in v1) | 1.039690 | 0.004502 | 1.039690 | 37 | 0.003783 | 0.895130 | 28 |
| `lstm_9` | 512/512/64 (More units) | 1.074033 | 0.004663 | 1.074033 | 39 | 0.005058 | 1.143134 | 44 |

Its values are validation metrics on a random 10% of shuffled, overlapping
windows, not later data, averaged over the last three epochs. The "MAPE" row
is the MAPE-loss model at batch 32; the "Baseline" row is the same loss at
batch 128. At batch 128, log-cosh beats the Baseline on all three validation
metrics, and "Fewer units" beats both. v1's second contribution, that a MAPE
loss gives the lowest validation error, is withdrawn. MSLE, which v1 says was
compared, appears only in earlier searches.

**How the traded model was chosen.** At least 42 LSTM configurations were
printed in four searches. Only the last search's `lstm_5` was backtested; it
was chosen on training MAPE ("lstm_5 performance well in training list").

## Evidence and reproduction

[R7](../../reports/r7-wang-zhang-retest/report.md) records the analysis, the
[frozen specification](../../reports/r7-wang-zhang-retest/preregistration.md),
and its [pre-run clarifications](../../reports/r7-wang-zhang-retest/addendum-2026-12-01.md).
The [manifest](../../reports/r7-wang-zhang-retest/evidence/a0/manifest.json)
pins code and inputs; the [tables](../../reports/r7-wang-zhang-retest/evidence/a0/tables.md)
point to the exact values in `summary.json`.

| Manuscript evidence | Source key |
| --- | --- |
| Notebook trace and TD3 rounding difference | `history.json` → `tables`, `facts.TD3_drawdown_precision` |
| Ensemble test, stability and per-seed interval | `A0.4.primary`, `A0.4.secondary.seed_mean` |
| Precision and minimum track record | `A0.5.power`, `A0.5.mintrl` |
| Deflated Sharpe and variance sensitivity | `A0.6.agents` |
| The 2021 reference portfolios and share limit | `A0.7` |

The four unobserved 2021 basket path metrics are explicitly unavailable, not
estimated from a substitute series. Both original authors are credited;
written arXiv guidance on the proposed replacement byline is still required.
