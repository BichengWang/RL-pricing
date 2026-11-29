# Changes from arXiv:2609.31870v1 to the stage-1 draft of v2

Draft of 2026-11-23, published in the repository on 2026-11-29 and not yet posted
to arXiv. Nothing in it is decided. It goes with `main.tex` (28 pages as
built on 2026-11-23) and lists: the decisions the draft assumes, the arXiv
Comments line, every change from v1 by section and by claim, the placeholders
and what fills each, and the text left to the authors. Section, table and
figure numbers refer to the built draft. "NEW-ID" is the id of the new report,
which is not chosen yet. The five main changes are in the box "What this
version changes" on page 1 of the draft.

## Assumed decisions

The draft follows the recommended option of each open decision. A different
choice changes the parts named here.

| Decision | Recommended option the draft uses | Where it shows in the draft |
| --- | --- | --- |
| WHITEBOARD row 13 | (c) two replacements under one title: this draft is stage 1, built on existing evidence and A0 | whole draft; "What this version changes" box; Sections 5 and 7 cite the stage-2 registration without results |
| Row 14 | (c) a new report id (NEW-ID); R0's verdicts, `preregistration.md` and `claims.json` untouched | `reports/NEW-ID/...` paths in Appendices E and F |
| Row 15 | (b) *Deep Reinforcement Learning for Equity Trading: Corrections and a Multi-Seed Re-Examination* | title, PDF metadata |
| Row 16 | (b) one notice to the co-author with every draft, proposed for 2026-12-07 | the author note and contribution 1's novelty sentence, each [to be completed by the authors] |
| Row 17 | (b) what v2 cites is published, with its sources, in `reports/NEW-ID/evidence/` | Appendix E (level constants file); the search records behind "we found no ..." |
| Row 18 | (a) stage 2 inside P2.6; A0 runs in December as an explicit exception; stage 1 posts only after A0 | every `[A0...]` placeholder; planning values marked in the abstract, Section 6.2 and Table 8 |
| Row 19 | (a) the point-in-time universe is deferred and stated as open | Section 9; claim C-95 |
| Row 20 | (b) the LSTM is not re-tested; its comparative claims and v1's second contribution are withdrawn; rows and Table 3 kept as relabelled records | Section 8; Tables 2 (trace) and 10 (Table 3 relabelled) |
| Row 21 | (a) the stage-2 technical defaults as a bundle | Section 5, "The registered stage-2 design" (one buffer of 100000 in both arms, 20 seeds, next-open fills, fresh initialisation, a trained-once arm at buffer 10000 (E1-10k), controls, SPY for alpha and beta, a later window) |
| Row 23 | (b) keep cs.LG, add q-fin.TR, ask to drop cs.MA, CC BY 4.0 for v2 | metadata of the submission only (below) |
| Row 6 | the seed-averaged series for tests against 1/N, the per-seed estimand as a column | Section 5; Table 15 |
| Drafting choice | full disclosure of the 2021 run history, including the 2021 README line, without a condition | Section 2.1, Figure 1, Appendix B (Table 13) |
| Drafting choice | the re-run of the 2021 notebooks (E2) is registered, not a gate | Section 5; ledger "Stage 2" column |
| Drafting choice | v1's Table 1 replaced by a schema | Table 3 |
| Drafting choice | R0 restated as post hoc distributions with both readings of 55.51%; C-05, C-69, C-81, C-89 "withdrawn", not "refuted" | Sections 2.1, 6; Appendix A |
| Drafting choice | the 2021 notebooks cited by commit `2c4428f` (deleted from `main` in `0feaad7`) | Sections 3, Appendix F |
| Drafting choice | the CS230 report cited, archived with its sha256, v1 called a heavy 2026 rewrite, corrections split by origin, three-date line | date line; Sections 1, 2.2, 3 |
| Drafting choice | alpha in both conventions, labelled | Section 3 (metrics), Appendix C |
| Drafting choice | one rulebook; for A0's readings, the prediction-interval rule at five seeds with the conjoint "above", the lab symbol beside | Section 5; Tables 6 and 7 |
| Drafting choice | the learning controls (untrained policies, equal weighting through the environment) are registered | Section 5, "The registered stage-2 design" |
| Authorship and consent | no default: [to be completed by the authors] (below) | author note, competing interests, novelty sentence, Responsibility (Section 2.3), Author contributions, Acknowledgments, Comments line |
| A0 registration, §16: D3, D4, D6, D8, D11, D12 | B as headline setup; PI rule; studentised circular block bootstrap as primary; DSR with normal moments, V = max(V, 1/T), markers 4, 21, 46; AMZN, NVDA and basket totals only for the cap; the README line in Appendix B | Sections 5 and 6; Tables 5 (cap), 13, 14, 15 |

Not relied on: row 22 (`terminated=True` frozen for the stage-2 runs) and the
venue; no sentence of the draft depends on them.

Choices made in drafting, not taken from a decision row:

- Fawcett's (2026) claim labels could not be checked against its appendix, so
  the draft defines its own three labels (superseded, kept, open) and cites
  Fawcett only as the nearest audit (Section 11).
- The deviation cases of Lakens (2024) are taken from its abstract; the case
  given to each deviation in Appendix D is the draft's own reading.
- The cap's dollar value is a table (Table 5), not a figure.
- v1 itself and the CS230 report have no entry in `references.bib`, so the
  draft names them in the text (arXiv:2609.31870v1; the report's title, date
  and sha256) and does not cite them by key.
- Appendix A names the stage-2 tests by the stage-2 registration's ids (E1,
  E1-10k, E1-L, E8, E4, E2), which `.plan/paper-v2.md` also uses.
- `\pdfoutput=1` is guarded so that the source builds with tectonic (XeTeX),
  as v1's source does not; pdfLaTeX on arXiv still sees it in line 1.

## arXiv Comments line (stage 1)

Not cumulative: v3 restates its own. Leads with the substantive content.

> v2: a correction of v1 by Bicheng Wang; the original study is by Bicheng Wang and Xinyi Zhang. Every Table 3 and Table 4 cell is traced to the 2021 notebooks (commit 2c4428f); includes a post hoc multi-seed analysis and a re-test registered at [S2-REG]. Withdraws the 55.5% annual return and the ranking it headed: a single unseeded run obtained after the replay buffer was changed; the earlier configurations had each been scored on the test window. Corrects one Table 4 drawdown (DDPG retrained: -27.70%, not -33.52%). The LSTM rows trade SPY without fees. Forward retraining is untested here. Claim table in Sec. 11. 28 pages. v1 (a 2021 course project, rewritten in 2026) remains available.


Metadata (row 23, option b, subject to arXiv's written answer): primary cs.LG;
add q-fin.TR; ask to drop cs.MA; licence CC BY 4.0 for v2.

## What changes, by part of the paper

| Part | v1 | Stage-1 draft |
| --- | --- | --- |
| Title | "... Benchmarking Actor-Critic Methods with Forward Retraining" | "... Corrections and a Multi-Seed Re-Examination" |
| Authors | Wang, Zhang (Stanford) | B. Wang as sole author, as `.plan/paper-v2.md` proposes; the author note and Author contributions credit both authors for the original study; "we" defined as B. Wang; arXiv support is asked what confirmation the byline change needs |
| Author contributions | 2021 split of the models | v1's sentence kept for the 2021 work; v1's 2026 text [to be completed by the authors]; this version added |
| Date | "June 8, 2021" | "CS230 report 2021-06-04; arXiv v1 2026-09-25; this version [DATE-V2]" |
| Abstract | DDPG headline, ranking, retraining effects, trade-off | a new abstract (1,427 characters), no "we" or "our" |
| Front matter | none | "What this version changes" box; competing-interests statement naming the lab |
| Sections | 1 Introduction, 2 Related Work, 3 Data, 4 Methods, 5 Results, 6 Conclusion | 1 Introduction, 2 Corrections, 3 Provenance, 4 Related work, 5 Design and statistics, 6 R0 post hoc, 7 Retraining (untested), 8 Forecast rule, 9 Universe, 10 Limitations, 11 Changes; Appendices A–F |
| Table 1 | five raw Yahoo rows | schema (Table 3) |
| Table 2 | processed-data sample | indicator list (Table 3) |
| Table 3 | nine LSTM rows, bolded | relabelled record, ten rows (`lstm_8` added), no bolding (Table 10) |
| Table 4 | twelve rows, bolded, "S&P 500" | kept as a record beside the stored values; one cell corrected; no bolding (Table 2) |
| Fig. 1 | overview | corrected (Figure 2) |
| New tables | – | corrections (1), trace (2), schema (3), setups (4), cap (5), R0 annual return and Sharpe (6, 7), power (8), reference points (9), claim table (11), claim ledger (12, Appendix A), run history and trial ledger (13), DSR (14), tests against 1/N (15), registration status (16) |
| New figures | – | 2021 sessions against R0 B (1), per-seed results (3), seed-averaged equity (4) |
| References | 23 | 69, each checked against its primary record; of v1's 23: 9 kept, 8 replaced by corrected entries, 6 dropped (the Kaggle notebook becomes a footnote) |


## Claim-by-claim change list

Ids are those of the claim ledger (C-01 to C-95; C-40 to C-48 are the nine
rows of v1's Table 3). Origin: 2021, present in the CS230 report of
2021-06-04; 2026, first written in the repository PDF of 2026-09-24 or in v1;
n.t., not traced. "Stage-2 test" names the registered test, if any.

| Id | v1 claim (short) | v1 location | Origin | Status in v2 | Basis | Stage-2 test |
|---|---|---|---|---|---|---|
| C-01 | Five SB3 actor-critic agents compared with a forecasting baseline | Abstract | n.t. | reworded | the baseline is an LSTM rule trading SPY alone, λ = 1, 2, no fees | – |
| C-02 | Data: 20 stocks, 2000–2020, indicators, log min–max scaling | Abstract | n.t. | description corrected | scaling only in the LSTM (range 0.2–0.8, fitted on 2000–2020); the DRL state is raw | – |
| C-03 | Train 2000–2018, test 2019–2020 | Abstract | n.t. | kept | 4,779 / 505 sessions, split 2019-01-01; LSTM rows 504 sessions | – |
| C-04 | Each agent trained once and with forward retraining | Abstract | n.t. | kept as a description; comparison untested | two yearly slices, expanding window, fresh model per slice, slice 2 starts in cash | E1, E8 |
| C-05 | DDPG highest annual return 55.5%, Sharpe 1.38, alpha 0.22 | Abstract | 2026 | withdrawn | obtained after earlier configurations were scored on the test window; not reached under R0's settings (Sec. 2.1); Sharpe inconclusive; alpha compounded against SPY, untested | E1-10k; E2; E4 |
| C-06 | DDPG highest beta, 1.24 | Abstract | 2026 | untested | R0's betas are against 1/N | E4 |
| C-07 | TD3 and SAC better risk–return balance: Sharpe 1.37 / 1.33, drawdowns about 25% | Abstract | 2026 | ranking withdrawn; levels inconclusive | DDPG's Sharpe is higher in v1's own table; order not determined by five seeds (Sec. 6) | E1-10k |
| C-08 | Retraining improves A2C, PPO, SAC; TD3 unchanged; DDPG 55.5 → 29.8 | Abstract | 2026 | untested | single runs; buffers differ; half of each retrained row is a second unseeded fit (Sec. 7) | E1, E8, E2 |
| C-09 | ...consistent with TD3's robustness to hyperparameters | Abstract | 2026 | untested | no sweep; R0's TD3 seed sd above DDPG's | – |
| C-10 | LSTM smallest drawdown (9.6%) and lowest beta (0.31) | Abstract | 2026 | withdrawn | a part-time SPY position without fees | – |
| C-11 | Trade-off: DRL return against forecast-driven low risk | Abstract | 2026 | withdrawn | confounded: SPY without fees against 20 stocks at 0.1% | – |
| C-12 | Constructed dataset with indicators and log scaling | Sec. 1 | n.t. | description corrected | as C-02; the vendor rows are not redistributed | – |
| C-13 | MAPE gives the lowest validation error | Sec. 1 | n.t. | withdrawn | "MAPE" row is batch 32; log-cosh beats the batch-128 Baseline; `lstm_7` beats both; random 10% validation | – |
| C-14 | Five agents, once and retrained, against the LSTM on 2019–2020 | Sec. 1 | n.t. | kept as a description | as C-04 | – |
| C-15 | Fig. 1 (2 LSTM + 1 dense; long if p̂ ≥ p; S&P 500; both trained on 2000–2018) | Fig. 1 | n.t. | description corrected | two dense layers; strict >; SPY; scaler fitted through 2020 (Fig. 2) | – |
| C-16 | The 20 largest-capitalisation S&P 500 constituents | Sec. 3 | 2021 | description corrected | list fixed 2021-05-16, after the test window; rule applied unrecorded (Sec. 9) | – |
| C-17 | They are a large share of the index's capitalisation | Sec. 3 | 2021, softened 2026 | dropped | no capitalisation data; 2021 wording "90%" | – |
| C-18 | Post-2000 listings excluded | Sec. 3 | n.t. | kept | FB, GOOGL, GOOG, TSLA, V, MA, PYPL replaced | – |
| C-19 | Yahoo Finance API | Sec. 3 | n.t. | kept | `yf.download` | – |
| C-20 | 105,680 rows = 20 × 5,284 | Sec. 3 | n.t. | kept | "(105680, 8)" in the stored output | – |
| C-21 | About a 90/10 split | Sec. 3 | n.t. | kept | 4,779 / 5,284 = 0.904 | – |
| C-22 | Table 1 caption: close outside the unadjusted low–high range | Tab. 1 | n.t. | description corrected | open, high and low are split-adjusted, not dividend-adjusted | – |
| C-23 | Table 1 cells | Tab. 1 | n.t. | kept; replaced by a schema | stored identically in every 2021 version; vendor prices not redistributed | – |
| C-24 | "We first check for missing data" | Sec. 3 | n.t. | description corrected | drop missing rows; fill the grid with 0; back-fill warm-up rows across tickers | – |
| C-25 | Seven trend-following indicators | Sec. 3.1 | n.t. | reworded | the 14 columns match; RSI and CCI are oscillators | – |
| C-26 | Table 2, "processed dataset" | Tab. 2 | n.t. | replaced by the indicator list | day-0 values back-filled across tickers, unscaled | – |
| C-27 | The U.S. market grew roughly exponentially | Sec. 3.2 | n.t. | dropped | uncited and qualitative | – |
| C-28 | Log min–max scaling helps a shallow network | Sec. 3.2 | n.t. | untested | no ablation | – |
| C-29 | "Single-stock" trading strategy | Sec. 4 | 2021 | description corrected | the instrument is the SPY ETF | – |
| C-30 | MSE weights the second error (20/0.1)² = 40,000 times more | Sec. 4.1.1 | n.t. | reworded | arithmetic right; the network's target is a log-scaled price, so the argument does not apply to it | – |
| C-31 | Compared MSE, MAPE, MSLE, Huber, log-cosh | Sec. 4.1.1 | n.t. | reworded | MSLE only in earlier searches, not in Table 3 | – |
| C-32 | MAPE showed less skew as prices rose | Sec. 4.1.1 | n.t. | dropped | no metric recorded | – |
| C-33 | MAPE gradient inversely proportional to the price | Sec. 4.1.1 | n.t. | kept | the derivation is correct | – |
| C-34 | Two LSTM layers and one dense layer most stable; bidirectional explored | Sec. 4.1.2 | n.t. | description corrected | Dense(32) + Dense(1); no bidirectional or GRU code in any 2021 commit | – |
| C-35 | Too many parameters overfit | Sec. 4.1.2 | n.t. | description corrected | "More units" worse on training too (1.074033 against 1.052367) | – |
| C-36 | Dropout added cost without improving metrics | Sec. 4.1.2 | n.t. | reworded | worse on all seven metrics; no cost recorded | – |
| C-37 | Training on all stocks works (Baseline against Single ticker) | Sec. 4.1.2 | n.t. | reworded | Single is SPY only; "all" is 21 tickers including SPY; validation sets differ | – |
| C-38 | Optional per-stock fine-tuning | Sec. 4.1.2 | n.t. | dropped | commented out, never run | – |
| C-39 | Table 3 caption | Tab. 3 | 2026 | relabelled | row definitions added; "MAPE" is batch 32 (Table 3 relabelled) | – |
| C-40 | Table 3, Baseline row | Tab. 3 | 2021 | record | `lstm_0`; cells match | – |
| C-41 | Table 3, Dropout row | Tab. 3 | 2021 | record | `lstm_1`; cells match | – |
| C-42 | Table 3, MSE row | Tab. 3 | 2021 | record | `lstm_2`; cells match | – |
| C-43 | Table 3, Huber row | Tab. 3 | 2021 | record | `lstm_3`; cells match | – |
| C-44 | Table 3, Log-cosh row | Tab. 3 | 2021 | record | `lstm_4`; cells match | – |
| C-45 | Table 3, MAPE row | Tab. 3 | 2021 | record | `lstm_5` (batch 32); cells match | – |
| C-46 | Table 3, Single ticker row | Tab. 3 | 2021 | record | `lstm_6` (SPY); cells match | – |
| C-47 | Table 3, Fewer units row | Tab. 3 | 2021 | record | `lstm_7`; cells match | – |
| C-48 | Table 3, More units row | Tab. 3 | 2021 | record | `lstm_9`; cells match; `lstm_8` added | – |
| C-49 | Rule: long if p̂ ≥ p | Sec. 4.1.3 | 2021 | description corrected | strict >; the 2021 report also says "higher or equal" | – |
| C-50 | A leveraged variant (λ > 1) evaluated | Sec. 4.1.3 | n.t. | kept | λ = 2, daily, no borrowing cost or fees | – |
| C-51 | Action a ∈ {−k, …, k} | Sec. 4.2.1 | n.t. | kept; k and its dollar value stated | k = 100; the cap's dollar value depends on the price level (cap table, Sec. 5) | E1-L |
| C-52 | Reward v′ − v | Sec. 4.2.1 | n.t. | kept | scaled by 10⁻⁶ | – |
| C-53 | State [b, p, h, x], 14 indicators | Sec. 4.2.1 | n.t. | kept | 321 raw numbers | – |
| C-54 | PPO is sample-efficient | Sec. 4.2.2 | n.t. | dropped | general and uncited | – |
| C-55 | A2C's one-step advantage r + γV(s′) − V(s) | Sec. 4.2.2 | n.t. | description corrected | generalised advantage with λ = 1 over five steps in the pinned library | – |
| C-56 | DDPG builds on Stable-Baselines3 | Sec. 4.2.2 | n.t. | kept; FinRL cited | all five agents ran through a FinRL 0.3.0 copy | – |
| C-57 | DDPG brittle to hyperparameters | Sec. 4.2.2 | n.t. | untested | configurations changed together with unseeded runs | – |
| C-58 | TD3 and SAC descriptions | Sec. 4.2.2 | n.t. | kept | textbook | – |
| C-59 | Walk-forward; the model never sees its slice | Sec. 4.2.3 | 2026 (clause) | kept; slice length stated | one-year slices, fresh model each | – |
| C-60 | Benchmark: the S&P 500 index | Sec. 5.1 | n.t. | description corrected | SPY ETF, Yahoo adjusted close | E4 |
| C-61 | Alpha and beta from a regression on the benchmark | Sec. 5.1 | n.t. | kept; convention stated | daily intercept compounded, (1+α_d)^252 − 1, zero rate, against SPY | E4 |
| C-62 | Table 4 caption and bold cells | Tab. 4 | 2026 | kept as a record; bolding removed | the 2021 report's caption has no benchmark and bolds nothing | – |
| C-63 | LSTM row | Tab. 4 | 2021 | record | SPY only, λ = 1, no fees, 504 sessions | – |
| C-64 | LSTM (leveraged) row | Tab. 4 | 2021 | record | λ = 2 | – |
| C-65 | A2C row (Sharpe 0.82) | Tab. 4 | 2021 | inconclusive (post hoc) | inside the interval in A and B, below in C; below every seed mean | E1 |
| C-66 | A2C (retrained) row | Tab. 4 | 2021 | untested | – | E1 |
| C-67 | PPO row | Tab. 4 | 2021 | inconclusive (post hoc) | Sharpe inside in every setup; annual return above in C | E1 |
| C-68 | PPO (retrained) row | Tab. 4 | 2021 | untested | – | E1 |
| C-69 | DDPG row (55.51%, 142.26%, 1.38) | Tab. 4 | 2021 | withdrawn | as C-05 | E1-10k; E2 |
| C-70 | DDPG (retrained) row | Tab. 4 | 2021 | corrected (drawdown -27.70%); other cells untested | stored −27.696%, Calmar 1.08; copy error in the 2021 report | E1 |
| C-71 | TD3 row | Tab. 4 | 2021 | inconclusive (post hoc) | inside in A and B; annual return and Sharpe above in C | E1-10k |
| C-72 | TD3 (retrained) row | Tab. 4 | 2021 | untested | – | E1 |
| C-73 | SAC row | Tab. 4 | 2021 | inconclusive (post hoc) | annual return above in A (not after adjustment), inside in B (38.52 ± 7.00 against 38.95) | E1-10k |
| C-74 | SAC (retrained) row | Tab. 4 | 2021 | untested | – | E1 |
| C-75 | LSTM has the lowest annual return | Sec. 5.2 | 2026 | withdrawn | different instrument and costs; the 2021 report called the return "middle" | – |
| C-76 | LSTM Sharpe in the middle of the range | Sec. 5.2 | 2021 | withdrawn | as C-75 | – |
| C-77 | LSTM smallest drawdown and lowest beta | Sec. 5.2 | 2026 | withdrawn | as C-75 | – |
| C-78 | Leverage doubles return, drawdown, alpha, beta; Sharpe unchanged | Sec. 5.2 | 2026 | kept; assumption stated | daily 2×, zero rate, no financing; the worst drawdown lasted one session | – |
| C-79 | Leveraged alpha 0.20, second to DDPG; beta 0.61 below every DRL agent | Sec. 5.2 | 2026 | ranking withdrawn; values untested against the index | compounded alpha against SPY | E4 |
| C-80 | LSTM interpretable and combinable | Sec. 5.2 | 2021 | dropped | speculative | – |
| C-81 | DDPG highest annual, cumulative, Sharpe, alpha | Sec. 5.2 | 2026 | withdrawn | as C-05 | E1-10k |
| C-82 | DDPG highest beta; one of the deepest drawdowns | Sec. 5.2 | 2026 | beta untested; drawdown kept | −33.516%, second deepest after the C-70 correction | E4 |
| C-83 | TD3 and SAC better balance (Sharpe, drawdown) | Sec. 5.2 | 2026 | ranking withdrawn; levels inconclusive | as C-07 | E1-10k |
| C-84 | Retraining differences for A2C, PPO, SAC, TD3, DDPG | Sec. 5.2 | 2021 | untested | as C-08 | E1, E8, E2 |
| C-85 | DDPG hard to tune per window; explains the gap | Sec. 5.2 | 2021, 2026 | withdrawn | one DDPG configuration in both slices; the buffer change after test results (corrections table, Sec. 2); "tuned" is from 2021, "individually" from 2026 | – |
| C-86 | TD3 stabilised training, less dependent on hyperparameters | Sec. 5.2 | 2021 | untested | no sweep | – |
| C-87 | TD3 nearly identical with and without retraining | Sec. 5.2 | 2026 (2021: an improvement) | untested; wording corrected | annual -0.11 pp, Sharpe -0.10, drawdown -3.44 pp, beta +0.22 | E1, E8 |
| C-88 | MAPE the most effective loss | Sec. 6 | 2026 | withdrawn | as C-13 | – |
| C-89 | DRL returns highest, led by DDPG's 55.51% | Sec. 6 | 2026 | withdrawn | as C-05; 1/N 28.52% and SPY 24.49% a year before costs | E1-10k; E8 |
| C-90 | LSTM smallest drawdown and market exposure | Sec. 6 | 2026 | withdrawn | as C-75 | – |
| C-91 | TD3: strong risk-adjusted results, stable across schemes | Sec. 6 | 2026 | untested | as C-86, C-87 | E1, E8 |
| C-92 | Limitation: survivorship bias | Sec. 6 | 2026 | kept; understated | the list was fixed after the test window | – |
| C-93 | Limitation: two-year test window | Sec. 6 | 2026 | kept | Sharpe SE about 0.69–0.71 on 505 sessions; v1's implied edges are below the detectable edge (power table, Sec. 6) | E8 |
| C-94 | Limitation: seed sensitivity, no variability reported | Sec. 6 | 2026 | kept | R0's seed sd of annual return 2.47–12.27 pp; v1's retraining differences inside two-run intervals (Sec. 7) | – |
| C-95 | Future work: point-in-time universe, longer walk-forward, multiple seeds | Sec. 6 | 2026 | partly addressed | seeds: R0, post hoc; walk-forward: registered; universe: open | E1, E8 |

In this list, "v1 location" is v1's own section, table or figure; in the
Basis column, Sec., Fig. and Table refer to the stage-1 draft.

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

## Placeholders and what fills each

Each appears in the draft in bold red brackets.

| Placeholder | Where | Filled by |
| --- | --- | --- |
| `S2-REG` | abstract, box, Sections 1, 5, 7, 11, Appendices A, D; Comments line | commit of the merged stage-2 registration (`reports/NEW-ID/preregistration.md`, planned merge 2026-12-21) |
| `A0-REG`, `A0-REG-DATE` | Section 5, Appendix D | commit and date of the merged A0 registration (`reports/NEW-ID/a0-registration.md`, planned 2026-12-21) |
| `A0-CODE`, `A0-OUT` | Appendices E, F | main commit holding A0's code, and the commit of its outputs (planned 2026-12-22 to 12-23) |
| `A0:T7-MDE`, `A0:T7` (planning-value marks) | abstract, Section 6.2, Table 8 | A0.5: the primary test's standard errors and MDEs, setup B; until then the planning values of the A0 registration's §9 stand, marked |
| `A0:F1N-min-p`, `A0:F1N-holm-count` | Section 6.2 | A0.4: smallest primary p of family F-1N and the number of Holm rejections out of 15 |
| `A0` cells of Table 15 | Appendix C | A0.4: primary p (generator seed 0), Holm-adjusted p, automatic block length, range of p over the block grid {1, 4, 8, 16, 32, 63}, per-seed Δ with its 95% interval |
| `A0` cells of Table 14, `A0:T10` | Appendix B | A0.6: DSR at N = 4, 21, 46, break-even N, PSR against 1.1049, for A2C, PPO, TD3, SAC and DDPG's DSR cells |
| `A0` cells of Table 9, `A0:T9` | Section 6.2 | A0.7: Sharpe and maximum drawdown of 1/N and of the 100-share basket at 2021 prices; cumulative return and drawdown of the one-pass DDPG (`history.json`) |
| `DATE-V2` | date line, Section 11 | posting date of v2 (planned 2027-01-04; fallback 2027-01-11) |
| `AFFILIATION-BW` | author block | B. Wang's affiliation for this version, as the owner records it |
| `CS230-ARCHIVE` | Section 3 | where the authors' copy of the CS230 report is archived with its sha256 `1169ac41…f18b` |
| `DECISION-D11` | Table 5 caption | the owner's ruling whether per-ticker cap values may be printed under the rule on vendor prices; drop the mark if not |
| `DATE-KAGGLE` | Section 8 footnote | the date the Kaggle notebook page is accessed for the citation |
| `CHECK-GRADZKI` | Section 4 | reading Grądzki (2026) in full; add the clause about v1's five algorithms only if the PDF confirms it, otherwise delete the mark |
| `NEW-ID` | Appendices E, F | the new report's id (row 14) |

The A0 registration draft (its §18) and the stage-2 registration draft
(Appendix B) use the same names for `A0-REG`, `A0-REG-DATE`, `A0-CODE`,
`A0-OUT` and the `A0:` values.

Before posting: set `\draftfalse`, remove every mark, and rebuild.

## Text to be completed by the authors

Each appears in the draft in blue brackets as "[to be completed by the
authors]": the author note, the
competing-interests statement, contribution 1's novelty sentence (Section 1),
Responsibility (Section 2.3), Author contributions, Acknowledgments, and the
Comments line above. If the co-author points to an error, it is fixed and
credited before posting (`.plan/lab-protocol.md`, Authors).

## Sources

Committed sources are cited in `main.tex` by path and commit. The prediction
intervals, predictive p values and Holm adjustments of Tables 6 and 7, and the
data of Figures 3 and 4, were recomputed for this draft from committed records
(R0's `summary.json`, sha256 `f568238a…627a`, and
`paper-2021-share-env-equity.json`, sha256 `8cead338…b4be`). They match the A0
registration's known items K3, K19 and K20 where those give a value. Other
sources are the private notes, which are not in the repository.

## Open issues

- v1 and the CS230 report need bibliography entries checked against their
  records before they can be cited by key.
- The Jobson–Korkie and Memmel references (Appendix C) are not in
  `references.bib`; they must be checked and added, or the column named
  without a citation.
- Grądzki (2026) must be read in full before the clause on v1's algorithm set
  is printed (CHECK-GRADZKI).
- The search scope of the novelty sentence rests on the searches of
  2026-11-21 and 2026-11-22; a later search before posting would update it.
- The CS230 report copy (sha256 `1169ac41…f18b`) is not yet archived;
  Section 3 and `CS230-ARCHIVE` depend on it.
- C-49's origin (2021: the "higher or equal" rule) is to be checked against
  page 3 of the CS230 report.
- The abstract's 1/N sentence rests on R0's own test (smallest p 0.133) until
  A0 runs. If A0's primary test rejects any cell, the abstract and Section 6.2
  change.
- The `\pdfoutput` guard was tested with tectonic only; the source has not
  been built with pdfLaTeX.
