# NEW-ID registration: stage 2 of the re-examination of Wang and Zhang, arXiv:2609.31870v1

> **Draft, published 2026-11-29.** This file is not a registration until it
> merges as `reports/NEW-ID/preregistration.md`, under the new report's id, in
> its own pull request; [`stage2-claims.json`](stage2-claims.json) becomes that
> report's `claims.json` with it. The decisions it assumes are still open on
> the whiteboard ([`WHITEBOARD.md`](../../../WHITEBOARD.md), rows 13 to 23), and
> its dates are the proposals of [`.plan/paper-v2.md`](../../../.plan/paper-v2.md).
> The A0 registration it cites is the draft
> [`a0-registration.md`](a0-registration.md) beside it.

Written [DATE-WRITTEN] (draft of 2026-11-23), before any run of the experiments it governs. It goes to Xinyi Zhang, the other author of v1, with the co-author notice of [NOTICE-DATE], and is committed to `main` on [MERGE-DATE], in its own docs-only pull request, before any code it names (`.plan/lab-protocol.md`, Pre-registration). The commit time of this file is the evidence that the plan came first. No file under `reports/NEW-ID/evidence/` and no result of these experiments may be committed before it. The file keeps the protocol's name, `preregistration.md`. Its results are "registered before the runs", never "pre-registered", because both windows had been examined before it was written (§3, SD-0). The one exception is E8-P (§5.7). In this file "we" and "us" mean the lab, not the two authors of v1.

The registration covers the second stage of P2.6 (`.plan/paper-v2.md`): the runs behind arXiv v3 and the new report NEW-ID. It has one core, five experiments that run on the laptop in a fixed queue (E3-0, E1, E1-10k, E8, E8-B: 894 fits); zero-fit replays and controls; E4, which needs no fits; E2, the re-run of the 2021 code on GitHub Actions; five optional items that start only by a date rule; one conditional follow-up (E3-0P); and E8-P, whose design is registered here and which the live track scores later, under a rule of its own registered before its freeze. The analysis-only items of stage 1 (A0) have their own registration, `reports/NEW-ID/a0-registration.md` ([A0-REG]); nothing here changes it.

§6 is the one rulebook. It holds every shared definition (SD-0 to SD-12): status words, the bridge gate, the price files, the families for multiple comparisons, the statistics, the verdict rules, the controls, the trial ledger and the queue. Every other section cites it by number and restates none of it. §7 maps each entry of `claims.json` to its rule. §8 holds the predictions, written before any run. Derivations are in Appendix A.

**What was looked at before writing**, so that nobody has to guess: v1's LaTeX source; the 2021 notebooks and their stored outputs in git history (`2c4428f`, `848a611`); the 2021 CS230 course report; R0's committed records (`reports/r0-wang-zhang-2026/`), including the 25 per-seed equity curves of setup B; the benchmark's committed records; the toolkit's source at `e965b20`; one download of the 20 tickers on 2026-11-22, from which price-level ratios, row counts and passive returns on 2019–2020 were computed (no agent was run on it); in the same download, the split and dividend records after 2020 of T, CMCSA, AMZN and NVDA and two T closes of April 2022, while E8's dates and row counts for 2000–2025 were checked without printing a price; and the literature listed in the private notes, which are not in the repository. No run of any experiment below has been made by us, on any window. The thresholds were written with R0's 2019–2020 results known; §3 states what that means for each result. Items marked **[INFERENCE]** are conclusions drawn from what was read. Items in square brackets with a colon, such as [HASH:F_U], are values that do not exist yet; Appendix B lists them.

## Assumed decisions

*Drafting section, removed when the owner's `decisions.md` entry merges.* The owner has not yet decided the open rows of `WHITEBOARD.md` (13 to 23) or the decisions listed in the private notes. This draft takes the recommended option of each. Where a different choice is made, the sections named in the last column change.

| Decision | Recommended option drafted here | Source | Sections affected |
| --- | --- | --- | --- |
| Scope and staging | two replacements under one title; stage 2 adds the registered runs under a new report | WHITEBOARD 13 (c) | all |
| Vehicle | a new report id, written NEW-ID; R0's verdicts, `preregistration.md` and `claims.json` untouched | WHITEBOARD 14 (c) | all; `claims.json` |
| Title held for both stages | *Deep Reinforcement Learning for Equity Trading: Corrections and a Multi-Seed Re-Examination* | WHITEBOARD 15 (b) | §1 |
| Co-author notice | one notice with every draft, proposed for 2026-12-07; this file merges 14 days after it; a second 14-day notice from 2027-02-22 | WHITEBOARD 16 (b); `.plan/decisions.md`, 2026-11-23 | header, §14 |
| Research notes | only what v3 and NEW-ID cite, with sources, in `reports/NEW-ID/evidence/` | WHITEBOARD 17 (b) | §3, Appendix C |
| Calendar | stage 2 inside P2.6; report and v3 on 2027-03-08 under a one-month cap waiver; P2.6 closes on stage 1 if the report is not out by 2027-03-22 | WHITEBOARD 18 (a) | §14 |
| Universe | the 2021 list of 20; a point-in-time universe deferred and stated as open | WHITEBOARD 19 (a) | §2, §3, §11 |
| LSTM | not re-tested; its comparative claims are handled in the paper, not here | WHITEBOARD 20 (b) | §4 |
| Technical defaults as a bundle | seeds, slices, environment, evaluation, baselines, risk-free rate, platform as below | WHITEBOARD 21 (a) | §5, §6, §10 |
| End of data | `terminated=True` frozen for every stage-2 run, declared, changed afterwards in its own step | WHITEBOARD 22 (a) | §5.1, §11 |
| Hyperparameters | the `848a611` notebook values; buffer 100000 in both arms of E1 and E8; E1-10k at 10000; per-episode DDPG/TD3 schedule, batch 128 | private notes | §5.1 |
| Retraining design | yearly slices; holdings carried; the 2021 cash restart as a zero-fit replay; fresh initialisation; slice 1 always O's saved model | private notes | §5.3 |
| Baselines | 1/N primary (B1, B2); SPY total return for S1, alpha and beta; `^GSPC` only where v1's wording needs it, labelled a price index | private notes | SD-3, §5.5 |
| Seeds and compute | 20 for E1, E1-10k, E8 (two blocks; E8 fallback 10) and R-S1; 10 for E8-B and the optional items except E11 (5); not 40 for E1 | private notes | §5, §9, §10 |
| E2 | attempted on Actions; DDPG O-10k at 20 replicates; seeded replicates as a declared deviation | private notes | §5.5 |
| Price levels | F_21 for E1, E1-10k, R-S1; F_8L for E8; F_8 only for E8-B and passive references; `e1l.csv` for E1-L; no dollar-cap code | private notes | SD-2, §5.2 |
| Evaluation | deterministic primary; sampled actions for A2C, PPO and SAC as a zero-fit replay | private notes | §5.1, §5.4 |
| Bridge scope | rung 0 with the conditional 0P; no ladder | private notes | §5.3 |
| Alpha | compounded and linear, both labelled | private notes | §5.5 |
| One rulebook | SD-0 to SD-12 as §6 states them, declared deviations from the lab table | private notes | §6, §11 |
| Primary metric and TD3 margin | E1 annual return; E8 log return per retrained year with v1's claims translated; margins ±1.49 pp and ±2.14 log points a year | private notes | SD-7, SD-8 |
| Risk-free rate | 0 for E1; 0 and DTB3 for E8 on a cash-credited series | private notes | §6 (SD-4 note), §5.5 |
| Venue | arXiv only | private notes | – |
| Platform | the laptop for every L2/L3 run; Actions for E2 only | private notes | §10 |
| Run history | stated in full and in neutral words (the buffer change after test-window results) | private notes | §2, §3 |
| R0 restated | R0 stays post hoc; the registered trained-once verdicts supersede R0's as the L2 test in stage 2; R0's verdicts, `preregistration.md` and `claims.json` untouched | private notes | §7, `claims.json` notes |
| Citations | the 2021 notebooks cited by commit (`2c4428f`, `848a611`) | private notes | §2, SD-2 |
| CS230 report | cited as the origin of Table 4's numbers; v1 described as a 2026 rewrite | private notes | header, §2 |
| Baseline estimand | the seed-averaged series for the families; the per-seed mean must also show an edge for a level ✅ | WHITEBOARD 6 | SD-4, SD-5 |
| Learning controls | registered reading, which decides which agents a general sentence may name | private notes | SD-10 |
| E8-D | registered as optional, by the date rule | private notes | §5.6 |
| Anchor tolerance | 1e-6 | private notes | SD-2 |
| Specification defaults | each specification's narrower decisions at their defaults, as amended in §15 | the six specifications (private notes) | §5, §15 |
| Specification open issues with no default, settled in this draft | no dated fallback price file; no correction rule for a second known-pattern defect; deterministic evaluation decides SAC's row; E4's random portfolios fixed at 10,000; R-eval seeded per traded slice; partial rules for unfinished optional items; the studentisation of SD-4(a) taken whole from A0's registration | §15 items 9, 13, 14, 17, 19, 25–27 | §5.2, §5.4–5.7, SD-4, SD-12 |
| Not relied on | the authorship facts ([to be completed by the authors]), the objection procedure, A0's December exception; arXiv metadata (WHITEBOARD 23) | private notes | – |

## 1. Question

v1 reports that, on 2019–2020, forward retraining improves A2C, PPO and SAC, leaves TD3 essentially unchanged, and lowers DDPG's annual return from 55.51% to 29.82%. Its Table 4 gives one number per agent and metric, each from a single unseeded run. R0 re-examined the trained-once rows at L2 with five seeds per agent under a post hoc registration, and did not test retraining (its Deviation 8). v1's own Limitations paragraph names three remedies: a point-in-time universe, a longer walk-forward evaluation and multiple random seeds.

We ask five things.

1. **The instrument.** Does R0's setup B reproduce at HEAD on a fresh hashed download (E3-0)? The other experiments run only if it does.
2. **v1's trained-once cells at L2.** At v1's 2021 hyperparameters and price levels, under the lab's next-open-fill protocol, with 20 seeds, is each printed value of Table 4 a plausible single draw (E1's trained-once arm for A2C and PPO; E1-10k for DDPG, TD3 and SAC, at v1's buffer of 10000)?
3. **v1's retraining claims at L2.** On 2019–2020, does refitting once before 2020 change each agent's result against training once, at the sizes v1 states (E1)?
4. **Retraining on a later window, at L3.** From 2021-07-01 to 2025-12-31, with v1's list and hyperparameters fixed in 2021, does yearly forward retraining change each agent's log return per retrained year (E8), and does that depend on the price basis (E8-B)?
5. **Context without verdicts.** How much do v1's same-close fills move the trained-once result (R-S1)? What are alpha and beta against SPY (E4)? Where do v1's values fall among re-runs of the 2021 code itself (E2)?

E1 decides v1's own claims and nothing more. A sentence about retraining in general rests on E8 alone and names only the agents that SD-10 labels "learned". Every statement carries the scope of §5.1: one configuration fixed in 2021, one list of 20 stocks, a 100,000-step budget, and a share environment whose observation holds raw prices, with a cap in shares.

## 2. Facts about v1, the 2021 setup and the data

| Item | Finding | Source |
| --- | --- | --- |
| v1 | Wang and Zhang, *Deep Reinforcement Learning for Equity Trading: Benchmarking Actor-Critic Methods with Forward Retraining*, arXiv:2609.31870v1, posted 2026-09-25. Results in Table 4 (`main.tex` lines 306–334, agent rows 318–331), discussion in §5.2 (lines 336–345), limitations at line 352 | v1's LaTeX source |
| Origin of the text | The numbers of Table 4 are in the authors' CS230 course report of 2021-06-04; the abstract, the ranking sentences and the Limitations paragraph were first written in 2026 | CS230 report; v1's source |
| Universe and windows | 20 stocks (AAPL, MSFT, AMZN, BRK-B, JPM, JNJ, UNH, HD, PG, NVDA, DIS, BAC, CMCSA, XOM, VZ, T, ADBE, PFE, CSCO, INTC), fixed on 2021-05-16 (`ceb0f21`), after the test window, by a rule that is not recorded; training 2000–2018; test 2019-01-02 to 2020-12-31, 505 dates | `rl/bench/tasks.py`; git history of the 2021 notebooks |
| 2021 configuration | `848a611`: A2C n_steps 5, ent 0.005, lr 1e-4; PPO n_steps 2048, ent 0.005, lr 1e-4, batch 128; DDPG and TD3 batch 128, lr 5e-4, no action noise; SAC batch 128, lr 1e-4, learning_starts 100, ent auto_0.1; buffer 10000 for the trained-once off-policy rows and 100000 for the retrained ones; 100k steps; raw observations; reward × 1e-6; hmax 100; $1,000,000; 0.1% a side; same-close fills; no turbulence rule; no seeds; DDPG and TD3 updated once per episode (SB3 0.11's defaults), SAC once per step; `predict` called without `deterministic`, so A2C, PPO and SAC traded sampled actions and the DDPG and TD3 actors were deterministic | `git show 848a611`; SB3 0.11.0a4 source |
| 2021 run history | The trained-once off-policy buffer changed from 100000 to 10000 between `3b608ce` and `848a611`, after the earlier trained-once configurations had been scored on the test window. DDPG's trained-once values across the sessions scored on the test window were 43.3536%, 45.7158%, 38.528% and 55.512%; `3b608ce`'s 31.534% is an artefact shared by DDPG, TD3 and SAC. A DDPG run at `total_timesteps=1` earned 38.394%. Monthly, quarterly and half-year retraining schemes were scored on 2019–2020 before the yearly scheme was kept | git history of the notebooks; stored outputs |
| v1's retrained rows | Two yearly slices. The 2019 half of each retrained row is a second unseeded fit, and slice 2 started from cash. For the off-policy agents the trained-once and retrained rows also differ in buffer | 2021 notebooks |
| R0 | Five seeds per agent in three setups, L2, post hoc; setups A and B are the same 25 trained policies. Setup B (share env, no turbulence rule): DDPG mean annual return 30.62% (sd 8.34 pp), best seed 40.49%; the best run of any agent 46.02% (SAC, B, seed 0); no agent's seed-averaged series beats 1/N (smallest one-sided p 0.133). Read through a five-seed 95% prediction interval instead of the best seed, 55.51% lies above the interval in setups A and C and just inside it in B ([5.258, 55.974], one-sided predictive p 0.0263). 1/N buy-and-hold in setup B: annual 0.2966, Sharpe 1.1049 | `reports/r0-wang-zhang-2026/` (`evidence/summary.json`); the interval recomputed from those records |
| Reference points, 2019–2020 | At 2021 prices and before costs: 1/N buy-and-hold 65.33% cumulative (28.52% a year at 252/505), SPY 55.12% (24.49% a year), and a basket of 100 shares of each stock 91.26% (38.21% a year) | the 2021 notebook's stored outputs (`2c4428f`, `rl_portfolio_trading.ipynb` cell 52); the 2021 anchor closes (`848a611`, cell 48) |
| Price levels | The share env caps trades at 100 shares, so levels matter. At 2019-01-02 the cap was worth $153,913 a session in AMZN and $13,541.98 in NVDA at 2021 levels, against $7,695.65 and $336.93 at R0's levels. HEAD's `fetch_data` re-bases each download to its last row | 2026-11-22 download; `rl/marketdata/yahoodownloader.py` |
| Known data defects | The Yahoo history of the 2026-11-22 download divides T's prices by a 1.324 "split" on 2022-04-11 and leaves earlier dividends undivided. CMCSA carries a 1.067 factor dated 2026-01-05 | 2026-11-22 download |
| Toolkit at `e965b20` | No single-agent walk-forward mode (the only retraining loop is the A2C/PPO/DDPG ensemble); hyperparameters can be set only from Python (`TrainConfig.model_kwargs`); evaluation is deterministic, hard-coded (`rl/autotrain/training.py:594`); every run writes performance tables; same-seed determinism of `run_training` is untested; SciPy is not in the lock | the code; `tests/` |
| Software lock | SB3 2.9.0, torch 2.14.1, numpy 2.5.3, pandas 3.0.5, gymnasium 1.4.0, yfinance 1.7.0, stockstats 0.6.9 | `requirements.txt` |

<!-- src: v1 line numbers re-checked 2026-11-23 against v1's source (sha256 30995e9c…). Repository line numbers at e965b20, re-checked on the merge commit [LINES]. -->

## 3. What was seen before registration, and what it means for each result

These looks shape the design. They are stated so that the report cannot be read as choosing its stance after the runs.

1. **2019–2020 has been scored many times.** In 2021 (the sessions and schemes of §2); by R0's 75 runs; by the benchmark's `paper-2021` task; and in the planning of this registration, which read R0 B's per-seed curves to set seed counts, planning standard deviations, predictions and detectable effects, and computed passive returns at each price basis. Every result on 2019–2020 (E3-0, E1, E1-10k, R-S1, E1-S, E1-L, E11, E2) is therefore **postdiction (window seen)**. None is evidence about generalisation.
2. **The configuration was set after scores on that window.** The 2021 hyperparameters were set after trained-once runs had been scored on 2019–2020, and the buffer of 10000 after the test-window results of §2. E1-10k re-runs that configuration on the same window; it can describe and replicate, not discover. Any benefit the configuration drew from that window accrues to the trained-once arm, so it biases F − O toward negative values on both windows [INFERENCE]; only the optional E8-D measures it.
3. **Design choices made with the window known**: buffer 100000 in both retraining arms (to keep a post-test choice out of the contrast); the yearly slice; 2021 levels (knowing that the cap's tilt helped a 100-each basket); the TD3 margin, taken from v1's SAC change; E1-10k itself. Not chosen on any look: the seeds 0–19, deterministic evaluation (the lab default) and next-open fills (the lab's L2 rule).
4. **2021-07-01 to 2025-12-31 is not unseen.** The people running the tests lived through it, and the 20 stocks were chosen in 2021 by a rule that is not recorded. No agent has been run on it by us. E8 is **registered before the runs, post-selection, not researcher-blind**. Its comparison with 1/N holds only under F_8L's cap regime and for one concentrated list.
5. **Price basis.** F_8L and F_8 were chosen by people who know which names split in the window. That is why E8-B measures the effect of the basis on F − O instead of asserting it.

**How the label appears.** In the report's first paragraph (`reports/TEMPLATE.md`); in every `claims.json` note, which begins "Registered before the runs" and names the status of SD-0; in v3's caption for each table; and in the wording rule of SD-0. Anything added after the first run is listed under "Deviations" with its date and reason (`.plan/lab-protocol.md`).

## 4. Claims, quoted from v1

Quotes are from v1's LaTeX source with the markup removed; line numbers are `main.tex`'s. C-nn is the row of v1's claim ledger (95 claims), Appendix A of the v2 draft (`docs/paper/main.tex`), which v2's claim table uses. Ids match `claims.json`, with an `-l2` or `-l3` suffix for the level. Cumulative return is a monotone function of annual return at a fixed number of sessions, so its cells take the annual-return verdict and have no entry of their own.

**Level cells** (v1's single-run values; rule SD-5):

| Claim ids | Row (line) | Quote | Cells | Arm that decides |
| --- | --- | --- | --- | --- |
| `a2c-once-*-l2` | C-65 (318) | "A2C & 20.47% & 45.23% & 0.82 & −31.11% & −0.03 & 1.02" | annual 20.47%, Sharpe 0.82, MDD −31.11% | E1-O |
| `a2c-retrained-*-l2` | C-66 (319) | "A2C (retrained) & 29.83% & 68.73% & 0.99 & −33.52% & 0.03 & 1.14" | 29.83%, 0.99, −33.52% | E1-F |
| `ppo-once-*-l2` | C-67 (321) | "PPO & 27.89% & 63.71% & 1.09 & −25.33% & 0.05 & 0.91" | 27.89%, 1.09, −25.33% | E1-O |
| `ppo-retrained-*-l2` | C-68 (322) | "PPO (retrained) & 32.16% & 74.84% & 1.30 & −22.84% & 0.10 & 0.84" | 32.16%, 1.30, −22.84% | E1-F |
| `ddpg-retrained-*-l2` | C-70 (325) | "DDPG (retrained) & 29.82% & 68.72% & 1.09 & −33.52% & 0.04 & 1.02" | 29.82%, 1.09; MDD at the stored −27.696% (the printed −33.52% is a copy error that dates from 2021; its position is printed beside) | E1-F |
| `td3-retrained-*-l2` | C-72 (328) | "TD3 (retrained) & 41.89% & 101.61% & 1.27 & −28.68% & 0.13 & 1.11" | 41.89%, 1.27, −28.68% | E1-F |
| `sac-retrained-*-l2` | C-74 (331) | "SAC (retrained) & 40.44% & 97.51% & 1.28 & −23.20% & 0.19 & 0.83" | 40.44%, 1.28, −23.20% | E1-F |
| `ddpg-once-*-l2` | C-69 (324); C-05 (63), C-81 (340), C-89 (350) | "DDPG & 55.51% & 142.26% & 1.38 & −33.52% & 0.22 & 1.24" | annual 55.51% (**primary cell**), Sharpe 1.38, MDD −33.52%, alpha 0.22, beta 1.24 | E1-10k |
| `td3-once-*-l2` | C-71 (327); C-07 (63), C-83 (340) | "TD3 & 42.00% & 101.93% & 1.37 & −25.24% & 0.18 & 0.89" | 42.00%, 1.37, −25.24%, 0.18, 0.89 | E1-10k |
| `sac-once-*-l2` | C-73 (330); C-07, C-83 | "SAC & 38.95% & 93.32% & 1.33 & −24.19% & 0.15 & 0.90" | 38.95%, 1.33, −24.19%, 0.15, 0.90 | E1-10k |

These are 21 cells for E1 and 15 for E1-10k: the 36 cells over which SD-5's predictive p is adjusted. Alpha and beta are against SPY total return from E4's series (§5.5); E1's rows get no alpha or beta verdict. For DDPG, TD3 and SAC, E1-O runs at buffer 100000, not v1's 10000, so its trained-once off-policy rows are printed labelled "buffer 100000" and decide nothing.

**Signed retraining claims** (rule SD-6 for the four signed parts, SD-8 for TD3, SD-9 for the composite):

| Claim ids | Quote | Line | c at L2 (E1, pp of annual return) | c at L3 (E8, log points a year, SD-7) |
| --- | --- | --- | --- | --- |
| `a2c-retraining-gain-l2`, `-l3` | "Forward retraining improves the annual return of A2C (20.47% → 29.83%)" | C-84 (342) | +9.36 | +14.94 |
| `ppo-retraining-gain-l2`, `-l3` | "…PPO (27.89% → 32.16%)" | C-84 (342) | +4.27 | +6.55 |
| `sac-retraining-gain-l2`, `-l3` | "…and SAC (38.95% → 40.44%)" | C-84 (342) | +1.49 | +2.14 |
| `ddpg-retraining-loss-l2`, `-l3` | "DDPG is the exception: its annual return falls from 55.51% to 29.82%." | C-84 (342) | −25.69 | −36.03 |
| `td3-retraining-unchanged-l2`, `-l3` | "…and leaves TD3 essentially unchanged (42.00% vs. 41.89%)"; "Its performance is nearly identical with and without forward retraining." | C-84 (342); C-87 (344) | −0.11; margin ±1.49 | −0.16; margin ±2.14 |
| `retraining-composite-l2`, `-l3` | "Forward retraining improves A2C, PPO, and SAC, leaves TD3 essentially unchanged, and reduces DDPG's annual return from 55.5% to 29.8%" | C-08 (63, abstract) | conjunction of the five parts | the same |

C-91's "stability across training strategies" (line 350) takes C-87's verdict; its "strong risk-adjusted performance" is reported against 1/N without a verdict.

**Claims tested without a verdict symbol, or not tested.**

- *Exploratory rankings*: "highest annual return, Sharpe ratio and alpha" (C-05, C-81), "highest market beta" (C-06), "better risk–return balance" (C-07, C-83, read as TD3's and SAC's MDD against DDPG's, at v1's printed gaps of 8.28 and 9.33 pp), "one of the deepest drawdowns" (C-82, a rank). Their per-pair results are printed and labelled exploratory (SD-3).
- *Status rows*: C-95's "longer walk-forward evaluation" is "delivered" if every gate passes and E8's block 1 finishes before the cut-off, and otherwise "registered and not run"; its "multiple random seeds" is delivered by E1, E1-10k and E8; its point-in-time universe is not delivered. C-93 (the two-year limitation) is answered by E8's result, printed beside it. C-04 and C-59 (the definition of forward retraining) are stated as implemented, with E8's slice scheme and the no-look-ahead test.
- *Not tested*: C-09 and C-86 (hyperparameter robustness; no sweep is run; the seed-dispersion ratio of TD3 to DDPG on E8's O arm is printed, labelled "not a test of hyperparameter dependence"), C-85 (per-window tuning; the 2021 code used one configuration for both slices), the LSTM's comparative claims, and Table 3.

<!-- src: v1 source lines 63, 309–331, 340–352; translated c recomputed 2026-11-23 from v1's printed cumulative returns: A2C 14.94, PPO 6.55, SAC 2.14, DDPG −36.03, TD3 −0.16. -->

## 5. Design

### 5.1 One driver, one configuration

E1, E1-10k and E8 use one driver and one configuration. Retraining is the only treatment between O and F; E1-10k and E8-10k change only the buffer; E8-D changes only the hyperparameter dictionary.

| Setting | Value in every stage-2 run except E3-0 (which runs R0 B's settings, §5.3) |
| --- | --- |
| A2C | `{"n_steps": 5, "ent_coef": 0.005, "learning_rate": 0.0001}` |
| PPO | `{"n_steps": 2048, "ent_coef": 0.005, "learning_rate": 0.0001, "batch_size": 128}` |
| DDPG, TD3 | `{"batch_size": 128, "buffer_size": 100000, "learning_rate": 0.0005, "train_freq": [1, "episode"], "gradient_steps": -1}`, no action noise; `train_freq` reaches SB3 as the tuple `(1, "episode")`, SB3 0.11's per-episode schedule |
| SAC | `{"batch_size": 128, "buffer_size": 100000, "learning_rate": 0.0001, "learning_starts": 100, "ent_coef": "auto_0.1"}` |
| Other SB3 arguments | `--model-kwargs` replaces `config.py`'s dictionary wholesale, so every key not listed takes SB3 2.9.0's default. Network sizes equal SB3 0.11's: DDPG/TD3 [400, 300], SAC [256, 256], A2C/PPO pi/vf [64, 64]; the actual `net_arch` is recorded per run |
| Budget | 100,000 steps per fit. Per-episode DDPG/TD3 fits finish the episode in progress; each run records `num_timesteps` and the gradient-update count |
| Environment | the share env; raw 321-number observation (`--no-normalize`); reward Δvalue × 1e-6; hmax 100; $1,000,000; 0.1% a side; `--no-turbulence`; next-open fills; HEAD's accounting (fee-inclusive buys, clean reset, N − 1 steps; #65, #80); `terminated=True` at the end of the data, frozen as R0 ran it |
| Evaluation | deterministic; the final model; no validation split. Sampled actions are the zero-fit replay R-eval (§5.4) |
| Seeds | 0–19 unless stated; seed s sets Python, NumPy, PyTorch, the env and the model; every refit of seed s uses seed s (common random numbers) |
| Initialisation | from scratch at every fit; no warm start; slice 1 of F is always O's saved model, re-traded without a fit |
| Boundary | holdings and cash carry across each slice boundary at no cost; the decision at the last close of slice k − 1 is made by slice k's model |
| Process | one process per fit; `PYTHONHASHSEED=0`; `OMP_NUM_THREADS`, `MKL_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS`, `OPENBLAS_NUM_THREADS` = 1 and `torch.set_num_threads(1)`; every run from the `requirements.txt` lock (with SciPy pinned, SD-4(d)), from one `main` commit named in the addendum of §13, with `pip freeze` kept |
| Blinding | every job runs with `--no-run-stats` or with its output redirected; the runner prints job names, exit codes and CPU and wall seconds only; checks print pass or fail and the largest relative difference, never a metric (SD-12) |

### 5.2 Price files and data gates

The files are defined in SD-2. Each is downloaded or built once, after the fetch code merges and before any fit, and is never committed: its sha256, rows, tickers, first and last date, retrieval time (UTC) and yfinance version go into `reports/NEW-ID/evidence/<experiment>/data.json`. Vendor prices are not redistributed (`.plan/lab-protocol.md`). A lost file is re-downloaded and both hashes and the difference in returns are reported; nothing is re-downloaded silently. If the pinned yfinance cannot download on the day, the download alone runs in a separate venv with the oldest release that works, and its version is recorded; the fits still run in the lock.

| Gate | Checks | On failure |
| --- | --- | --- |
| Pre-T0 checks (F_H) | 105,680 rows, 20 tickers, 5,284 dates; the 505 dates from 2019-01-02 to 2020-12-31 equal R0 B's; 4,779 dates before 2019; finite positive O/H/L/C; F_H equals F_U back-adjusted by `total_return_factors` to 1e-12 relative; 252 sessions in 2019 and 253 in 2020 | G0 (SD-1) |
| T0 (SD-1) | on F_H and on F_H′, the same download repeated minutes later | SD-1 outcome codes |
| F_21 build (SD-2) | the T branch; k from the pre-test anchors; constancy at all four anchors within 1e-6; agreement with the registered constants within 1e-6 ([K21]); daily returns of F_21 equal F_H's to 1e-12 for the 19 tickers other than T; a close-to-close 1/N on F_21 gives 65.33% cumulative within 0.01 pp | stop E1, E1-10k and every 2019–2020 arm; no substitution. A failure of agreement alone is not a stop (SD-2) |
| T-S (F_21S) | same columns, rows and order as F_21; every column except `open` bit-identical; open_t = close_{t−1} for every row after a ticker's first; rectangular, no duplicates; two builds give one sha256; sha256(F_21) equals the hash in every paired base-arm manifest; `prepare_data` returns train and trade frames equal in every column except `open`; rows with open outside [low, high] are listed (descriptive) | R-S1 and the E1-S training arm do not run |
| G1, completeness (F_8) | all 20 tickers on every session 2000-01-03..2025-12-31 (6,539 sessions each on the 2026-11-22 pre-check); no duplicate (date, ticker); no missing or non-positive O/H/L/C; no missing volume; the union of dates equal to SPY's and `^GSPC`'s | stop E8, E8-B and their variants; no substitution of tickers, dates or source |
| G2, anchors (F_8 → F_8L) | on 2000-01-03, 2018-12-31, 2019-01-02 and 2020-12-31 the ratio of the 2021 anchor close to F_8's close is constant per ticker within 1e-6, T included after its branch; k_i is the median of the four ratios | stop and report. No correction rule exists for a ticker other than T (§15, item 13) |
| G3, T correction | T's 2019-01-02 → 2020-12-31 return equals 10.56% with the correction and 15.27% without, within 5e-5; if no correction was applied, the uncorrected return must equal 10.56% | stop |
| C, completeness (`e1l.csv`) | all 20 tickers on each of the 5,284 dates 2000-01-03..2020-12-31 | E1-L does not run; no substitution |
| L0, agreement with F_8 (`e1l.csv`; recorded, not a gate) | for each ticker and each of O/H/L/C, the ratio of F_8's 2000–2020 rows to `e1l.csv` has max/min − 1 ≤ 1e-6 over all 5,284 dates, and volume is identical | E1-L still runs on SD-2's construction; the report states the failure |
| P6, after the E1-L runs | 1/N buy-and-hold identical on `e1l.csv` and F_21 within 1e-9 relative on every date | E1-L is void as a level-only contrast; the build error is fixed and reported, and the runs are repeated on the corrected file |

Cross-day stability is reported, not gated: F_H's hash is compared with the 2026-11-22 file's (`b31ff5e9…59f6`), and the largest relative difference by ticker is printed separately for 2000–2018 and 2019–2020. No fallback file is registered: a gate failure stops the affected runs (§15, item 9).

### 5.3 The core experiments

**E3-0, the bridge (rung 0).** Question 1 of §1. 25 fits: five agents × seeds 0–4 at R0 B's settings at HEAD (80,000 steps; `config.py` hyperparameters; SB3 2.9's per-step schedule; VecNormalize on observations; reward × 1e-4; hmax 100; $1M; 0.1%; next-open fills; `--no-turbulence`; deterministic evaluation; train 2000-01-01..2018-12-31, trade the 505 dates) on F_H, plus two same-seed replicates (R-det: A2C and DDPG, seed 0) at full length. Seed-major order on 8 workers; R-det last. Its tests and outcome codes are SD-1. It writes no `claims.json` entry: its two bridge verdicts are about R0's instrument, not claims of a paper. It licenses the data, loader, env, fills and evaluation path, not E1's new driver, kwargs or level transform, which their own tests check. Conditional arms: T0′ (F_H with T's pre-2022-04-11 dividends divided by 1.324; no fits) if T0 fails; E3-0P (§5.6) if T2 rejects or a bridge verdict is ◐. If E3-0 has not finished by 2027-01-18, E1 waits and the delay is recorded; no part of E3-0 is skipped and no partial set is scored. 27 fits, 2.48 CPU-h.

**E1, forward retraining against training once on 2019–2020.** Questions 2 and 3. Arms, on F_21, all five agents, seeds 0–19:

- **O:** one fit on the sessions 2000-01-03..2018-12-31; trades the 505 dates 2019-01-02..2020-12-31.
- **F:** slice 1 (2019) is O's saved model of the same agent and seed, re-traded without a fit; its account values must equal O's through 2019-12-31 within 1e-9 relative (T-5). Slice 2 (2020) is a fresh model fitted on 2000-01-03..2019-12-31 (5,031 sessions); its first decision is on the 2019-12-31 close, filled at the 2020-01-02 open, from slice 1's terminal cash and holdings. The F − O contrast therefore rests on one refit evaluated on 2020's 253 returns, and the report says so in the sentence that gives the result.

Order: T-1 (seed 0 of each agent fitted a second time; 5 fits); block 1 (seeds 0–9: all O fits, then the F refits, each F job after its O); block 2 (seeds 10–19); then the replays and controls of §5.4. The decided cells are in §4. 205 fits, 23.79 CPU-h.

**E1-10k, v1's trained-once off-policy rows at their own buffer.** Question 2 for DDPG, TD3 and SAC. Identical to E1-O except `buffer_size` 10000; seeds 0–19 in two blocks of 30 fits, a block counting only if all 30 finished; run after E1. Zero-fit additions: R-eval for SAC (v1's SAC traded sampled actions; the deterministic mode decides, R-eval is printed beside, and any cell where the two modes give different verdicts is listed with both); R-init and the other controls of SD-10; R-S1 (§5.4). Descriptive contrasts: the buffer effect, E1-10k − E1-O, and the as-coded contrast of v1's rows, E1-10k against E1's R-cash (once at 10000 against retrained at 100000 with the cash restart), with E1-F beside it. For C-69 the best-of-k bounds and the empirical quantile of SD-11 are printed. 60 fits, 10.83 CPU-h.

**E8, forward retraining against training once on 2021-07-01..2025-12-31.** Question 4. On F_8L, all five agents, seeds 0–19 in two blocks of ten (registered fallback: block 1, seeds 0–9):

- **O:** one fit on 2000-01-03..2021-06-30 (5,408 sessions). The **registered O account** is the replay of that saved model through the same five-slice assemble step as F, holdings carried (zero fits). `run_training`'s own continuous account is kept as the check G4 and must equal it on all 1,131 dates.
- **F:** five slices, 2021-07-01..12-31 (128 sessions), 2022 (251), 2023 (250), 2024 (252), 2025 (250). Slice 1 is O's saved model. Before each of slices 2–5 a fresh model is fitted on 2000-01-03 to the last session before the slice (5,536, 5,787, 6,037 and 6,289 sessions). The O fit and the four refits of an agent and seed are independent jobs and run in parallel.

Order within a block: seed ascending, then A2C, PPO, DDPG, TD3, SAC, then O and the refits for 2022–2025. Seed 0's G4 is checked for all five agents before seed 1 starts; a G4 failure does not stop the runs (§12). A job that exits non-zero, misses a required file or writes a non-finite value is re-run with the same seed at most twice; if it still fails, seed s is dropped from both arms of that agent, and no other seed replaces it. Two determinism duplicates (seed-0 O fits of A2C and DDPG) enter only the determinism table. Sharpe is reported at rf = 0 and in excess of DTB3 on a cash-credited series (SD-4, note). The decided claims are in §4; C-95's status follows §4. 502 fits, 58.23 CPU-h.

**E8-B, the price basis of E8's contrast.** A2C and PPO under E8's design on F_8 (whose training levels carry the window's own splits and dividends, a look-ahead declared here), seeds 0–9, after E8's block 2. Per agent and seed, (F − O on F_8) − (F − O on F_8L), in SD-7's unit, with a 95% seed interval: **"basis-robust"** if it contains 0, otherwise **"basis-dependent"**, and the general sentence about retraining is then scoped "on F_8L". No verdict; outside every family. 100 fits, 1.93 CPU-h.

### 5.4 Zero-fit replays and controls

All are inference over saved models or scripted policies on the registered files; none adds a fit. Each is descriptive unless SD-10 gives it a registered reading.

| Replay or control | Definition | Applied to |
| --- | --- | --- |
| R-cash | F's later-slice models trade from cash equal to the previous slice's final value, holdings liquidated at no cost: v1's 2021 boundary rule | E1, E8 |
| R-eval | saved models re-traded with sampled actions (`deterministic=False`), the generator seeded with the run seed at the start of each traded slice; one trajectory per model, not repeated or resampled. Zero by construction for DDPG and TD3, whose SB3 actor ignores the flag | E1 (O and F), E1-10k (SAC), E8 (A2C, PPO, SAC); E1 also R-eval × R-cash |
| R-fee | re-traded at 0 bp. E1: a break-even fee interpolated from the 0 and 10 bp curves, labelled approximate. E8: the break-even fee from the recorded 0.1% trades held fixed (account at fee f = recorded account + (0.001 − f) × cumulative traded notional at F_8L's fill opens), the per-side f in [0, 0.01] at which the seed-averaged series' Sharpe equals 1/N buy-and-hold's at the same f, by bisection, "none in range" if there is no crossing | E1, E8 |
| R-max | a scripted always-buy policy (action +1 for every stock at every decision) in the same env, data and fees, and one copy at 0 bp | E1, E8; E1-L on both files |
| R-S1 | E1-base seeds 0–19 (E1-O for A2C and PPO, E1-10k for DDPG, TD3 and SAC) replayed on F_21S (same-close fills). Contrast e = AR(R-S1) − AR(E1-base), paired by seed; tests and labels in SD-3 and §7 | E1-base |
| R-S-F | E1's O and F slice-2 models replayed on F_21S: the evaluation part of the fill effect on F − O | E1 |
| R-init, R-1N-env, diagnostics | SD-10 | E1, E1-10k, E8, the R-S1 base |
| Reference series | 1/N buy-and-hold (fractional shares, cash split at the second date's open, fee stated), 1/N rebalanced every 21 sessions, the 100-each basket, SPY total return, cash; all with the agents' fees; 1/N also without the T correction. In E8 the passive references are computed on F_8L and on F_8 | every experiment |

### 5.5 E4 and E2

**E4, alpha and beta against the S&P 500 (zero fits, seconds).** Hashed SPY (total return, self-adjusted from close and dividends by the same loader), `^GSPC` (labelled a price index, used only where v1's wording needs it) and FRED's DTB3 (through R1's `reports/r1-finrl-ensemble/evidence/l1.py`, the rate known at the previous session, accrued as rate/252). For R0's 75 runs and every new arm, per run and on the seed-averaged series: alpha compounded as v1's empyrical 0.5.5 computed it and linear as `rl/bench/scoring.py` does, with conversions; beta; Newey–West standard errors with the lag rule of `rl/bench/scoring.py`, and a fixed-b column with bandwidth S = 1.3√T. It supplies the alpha and beta cells of E1-10k (§4) and family S1. Its hindsight check: 10,000 long-only portfolios of the 20 stocks, weights drawn uniformly on the simplex with NumPy `default_rng(0)`, bought at the first open of the window with the agents' fee and held, against SPY total return on 2019–2020 and on E8's window; printed are the share of portfolios whose return exceeds SPY's and the quantiles of their annual return and Sharpe, with 1/N beside [INFERENCE: the count, weight law, generator and printed statistics are fixed here; the private notes name the check without them]. Outside every family. The DTB3 series is hashed and not redistributed until FRED's terms have been read.

**E2, the 2021 code re-run (GitHub Actions; not a gate).** The notebooks at `2c4428f`, exported in their recorded execution order, run in a pinned container (Python 3.8, SB3 0.11.0a4, torch 1.7.1, gym 0.18.0, pandas 1.1.5, empyrical 0.5.5, pyfolio at `4b901f6`), on data rescaled to the 2021 anchors with T corrected, with the 2021 behaviours kept. Arms O-10k, F-100k and O-100k, 10 replicates each (150 fits), and DDPG O-10k at 20 (+10). Replicates are seeded, a declared deviation: a seed fixes the draw without changing the distribution it is drawn from [INFERENCE]. The downloader is a replacement, declared. Output: the empirical quantile of each v1 value among the replicates of its cell. Outside every family: at 20 replicates the smallest attainable p is 1/21 = 0.0476, above Holm's first bar in any family of three or more. No `claims.json` entry; the quantiles are printed beside the L2 verdicts as L1 context. If the container does not build by the cut-off, v3 states that no L1 re-execution exists, and why.

### 5.6 Optional items and the conditional follow-up

Each optional item starts only if every item ahead of it in SD-12's queue has finished and the date is no later than 2027-02-01. All are descriptive, outside the verdict families, and add no `claims.json` entry.

| Item | Design | Seeds | Fits, CPU-h | Reported as |
| --- | --- | --- | --- | --- |
| E1-S training arm | E1-base trained and traded with same-close fills (on F_21S), paired by seed with E1-base; with R-S2 (its models replayed on F_21) it completes a 2×2 of training fills by evaluation fills | 0–9 | 50, 5.80 | the training term added to R-S1's evaluation term; FS-P, the agent-stratified mean of the 50 differences with a pooled-within-agent t interval (df 45); pairs are formed on the seeds both arms have, and an agent with fewer than 8 pairs gets ? |
| E1-L | E1-O's design on `e1l.csv` (HEAD's basis back-adjusted to 2025-12-31, 2000–2020) | 0–9 against every scored E1-O seed | 52 (50 + 2 determinism), 6.00 | the agent-averaged Δ̄ (E1-L − E1-O, annual return, equal agent weights) with a Welch interval and a ±5 pp TOST; per-agent family L (Holm, descriptive); labels L-neg, L-pos, L-eq, L-?; mechanism diagnostics (AMZN+NVDA weight in 2019; first session with an NVDA position of at least $50,000, session 505 if never reached); a paired-by-seed and an equal-n sensitivity; a percentile date interval (B = 20,000, seed 0); a "level-robust" or "level-dependent" clause appended to the notes of C-65 and C-67. If seeds 5–9 are unfinished at the cut-off, seeds 0–4 are scored against every scored E1-O seed, labelled "5 seeds by the cut-off rule"; if seeds 0–4 are unfinished, E1-L is reported as not run |
| E11 | trained-once DDPG and SAC at 400,000 steps | 0–4 | 10, 7.22 | the budget sensitivity; every claim is otherwise scoped to 100k steps |
| E8-10k | trained-once DDPG, TD3 and SAC at buffer 10000 on E8's window | 0–9 | 30, 5.42 | family B2-10k (descriptive); whether the 2021 buffer change carries over to a later window |
| E8-D | E8's O and F arms at SB3 2.9's library defaults (`--model-kwargs '{}'`: DDPG and TD3 lr 1e-3, buffer 1,000,000, batch 256, one update per step; SAC lr 3e-4, buffer 1,000,000, batch 256, ent "auto"; A2C lr 7e-4, n_steps 5, ent 0; PPO lr 3e-4, n_steps 2048, batch 64, ent 0); at most six concurrent jobs, because a 1,000,000-transition buffer is about 2.57 GB per process | 0–9 | 250, 29.01 (a lower bound) | family R2-D; E8's F − O on the same seeds beside it; the size of the selection asymmetry of §3 item 2 |
| **E3-0P** (conditional) | rung 0 on F_R0 = F_H × c_tic, R0's rebuilt levels (c_tic = F(2020-12-31)/F(D) over a fresh dividend fetch F_U, D = 2026-10-14), with the attribution contrast rung 0 against 0P | 0–4 | 25, 2.32 | SD-1 outcome codes G2, G2′, G3 |

### 5.7 E8-P, registered only

A prospective continuation of E8's F arm: the agents are refitted through a freeze date [E8-P:FREEZE-DATE] in 2027, the freeze is timestamped in CI, and the frozen policies are scored on sessions after it by the live track. 100 fits, 11.6 CPU-h, after a share-env frozen-policy replay exists (none exists at `e965b20`). Its metric, comparison and verdict rule are not fixed here: they and the freeze date go into E8-P's own registration, merged before the freeze, and until then E8-P is registered as a design only [INFERENCE: the design names no rule for it]. Because its sessions lie after its freeze, E8-P is the one item that may then be called pre-registered. It is not reported in v3.

## 6. The rulebook: shared definitions SD-0 to SD-12

Every verdict, family, statistic, gate and stopping rule of this registration is defined here, once. After the merge, only a dated addendum merged before the first fit may settle an open implementation detail (§13). It names the code commit and data hashes, states that no result exists, and changes no claim, threshold, verdict rule, family, arm, seed, window or cut-off. The addenda that SD-1's codes G0, G3 and G? call for are different: they are written after a gate result is known, say so, and are reported as deviations.

**SD-0. Status words.** "Registered before the runs", never "pre-registered" (reserved for E8-P). Results on 2019–2020 are "postdiction (window seen)". E8 is "registered before the runs, post-selection, not researcher-blind". Every verdict shows its level: L2 for 2019–2020, L3 for E8. Every "not detected" reads "no evidence of …; effects larger than X are excluded", never "no effect" or "no skill".

**SD-1. The bridge gate (E3-0).**

- *T0, the data.* 1/N buy-and-hold on uncorrected F_H matches R0 B's committed 1/N curve (`reports/r0-wang-zhang-2026/evidence/paper-2021-share-env-equity.json`) within 1e-5 relative on all 505 dates (annual 0.2966, Sharpe 1.1049), on F_H and on F_H′. The runner refuses to start any fit unless the tree it runs from holds `reports/NEW-ID/evidence/e3-0/t0.json` with a pass (or a G0′ record), merged to `main` in its own pull request.
- *T1, exact identity* (descriptive): first relative deviation above 1e-6 per run.
- *T2, the consistency test.* Family T2 = {Q_ann, Q_sh}, Holm at 0.05. For metric m and agent a, t_a = (x̄ − ȳ)/(s_p √(1/5 + 1/5)), rung-0 values x against R0 B's y, s_p the pooled within-group sd; Q_m = Σ_a t_a². Null: exchangeability of the ten values within each agent, independently across agents (252⁵ = 1.016e12 stratified splits). The exact p is computed by meet-in-the-middle with no randomness; a Monte Carlo check with B = 100,000 stratified draws, generator seed 0, p = (1 + count)/(1 + B), must agree within 3 Monte Carlo SE, or the scorer stops. The ten per-agent exact tests (252 splits each) are printed, descriptive.
- *Bridge verdicts*, per metric, after T0 passes: ✅ ("consistent at this resolution") if Q_m is not rejected and every agent's simultaneous 99% Welch interval of Δ_a contains 0; ◐ if Q_m is not rejected but one interval excludes 0 (this triggers 0P as a rejection does); ✗ if Q_m is rejected; ? if T0 failed or fewer than 5 seeds finished for any agent after one rerun.
- *Outcome codes:*

| Code | Condition | Consequence |
| --- | --- | --- |
| G0 | a pre-T0 check fails; or T0 fails on F_H or F_H′ and T0′ fails | no fit; E1, E1-10k, E8 and E8-B wait for a registered addendum |
| G0′ | T0 fails, T0′ passes | rung 0 runs on the T-corrected F_H; v3 states that R0's file lacked T's defect; then G1 to G? |
| G1 | T0 passes, both bridge verdicts ✅ | E1, E1-10k, E8 and E8-B proceed |
| G2 | a bridge verdict ✗ or ◐; 0P's bridge verdicts both ✅; and the attribution contrast (rung 0 against 0P, the same statistic, its own Holm family over the metrics that were ✗ or ◐) rejects for each | proceed; v3 states that R0 B's numbers depend on the price basis, with the size of the shift |
| G2′ | as G2, but the attribution contrast does not reject | proceed; v3 states the break and that its attribution is not established |
| G3 | a bridge verdict ✗ or ◐, and a 0P bridge verdict ✗ or ◐ | stop; resume only under a registered addendum; R0's statements resting on setup B carry that caveat in v3 |
| G? | fewer than 5 seeds for any agent after one rerun (rung 0 or 0P) | the scorer prints no metric; a registered addendum, merged before any metric is read, says how the incomplete set is reported |

- *T3, a precision statement with no verdict.* The shift pooled over the five agents, D̄_m = (1/5) Σ_a Δ_a, with its Welch–Satterthwaite 90% interval. If it lies inside ±7.5 pp (annual return) or ±0.18 (Sharpe), v3 may write that the pooled shift lies within that margin; otherwise it prints the interval. T3 enters no family and no outcome code.
- *Wording:* "R0 B reproduces at HEAD; the test detects a common shift of 11 pp or a single-agent shift of 22–42 pp at 80% power, at R0 B's seed sds", never "equivalent".

**SD-2. Price files.**

- **F_U, F_H:** split-adjusted prices with dividends (`fetch_unadjusted`) and HEAD's `fetch_data`, for the 20 tickers, 2000-01-01..2021-01-01 (end exclusive), downloaded in one session, plus F_H′ minutes later.
- **F_21** (one builder, `levels.py`, and one hash for every 2019–2020 arm): (1) T's pre-2022-04-11 dividends are divided by 1.324 only if the defect is present, i.e. T's four uncorrected anchor ratios spread by more than 1e-3 and the corrected ones by at most 1e-6; with no defect, no correction is applied and the report says so; if neither version is constant to 1e-6, the build stops. (2) For each ticker, k_tic is the mean of the ratios 2021 close ÷ F_H close on the pre-test anchors 2000-01-03 and 2018-12-31; the test-period anchors only check. The 80 anchor closes are read at build time from `git show 848a611:rl_portfolio_trading.ipynb` (cell 48), so no new vendor price is committed. (3) Constancy: every one of the four anchors (2000-01-03, 2018-12-31, 2019-01-02, 2020-12-31) satisfies |F_H × k_tic ÷ 2021 close − 1| ≤ 1e-6; a failure stops. (4) Agreement: |k_tic ÷ k_registered − 1| ≤ 1e-6 against the registered constants [K21] (T: 1.279109394); a ticker that passes constancy and fails agreement proceeds with the recomputed k and is listed. (5) A split dated after 2026-11-22 multiplies k by the split ratio, read from the split table recorded with F_U. F_21 = F_H × k_tic on O/H/L/C. v3 says these levels are an artefact of the 2021 download date.
- **F_21S** = F_21 with open_t := close_{t−1} (same-close fills emulated as data).
- **F_8** = `f8_unadjusted.csv` (the 20 tickers, 2000-01-01..2026-01-01, split-only O/H/L/C with dividends), T's pre-2022-04-11 dividends divided by 1.324 under (1)'s condition, back-adjusted by `total_return_factors` to the last row, O/H/L/C scaled by one factor.
- **F_8L** = F_8 × k_i per ticker, k_i the median of the four anchor ratios of G2: E8's run file. Its returns are F_8's; on every date up to 2020-12-31 its closes equal the 2021 anchors within 1e-6; after the window's splits it keeps the pre-split scale (AMZN at 20 times its as-traded price after 2022-06-06; NVDA at 4 times after 2021-07-20 and 40 times after 2024-06-10).
- **`e1l.csv`** = F_21 × c_tic, c_tic the per-ticker ratio F_8/F_21 over the training rows; T corrected as F_21.
- The cap's dollar value is printed for AMZN, NVDA and the basket totals at 2019-01-02 and 2021-06-30 on each basis.

**SD-3. Families**, Holm at 0.05 within each:

| Family | Members | Use |
| --- | --- | --- |
| R1 | E1's five F − O contrasts (SD-7 unit), two-sided paired t | Z of SD-6 at L2 |
| R2 | E8's five F − O contrasts, two-sided paired t | Z of SD-6 at L3 |
| B1 | 13 fixed members: E1-O × 5, E1-F × 5, E1-10k × 3, each against 1/N buy-and-hold, one-sided ΔSharpe (SD-4(a)); a member that did not run counts at p = 1, so the Holm bars do not depend on which runs finished; scored once, after E1-10k's runs or the cut-off | the edge condition of SD-5 |
| S1 | the same 13 against SPY total return, the same rule | secondary; v1's own baseline |
| B2 | E8's 10 (O × 5, F × 5) against 1/N buy-and-hold, fixed | secondary, printed against C-89 and C-91; no verdict |
| B2-10k | E8-10k's 3, only if run | descriptive |
| R2-D | E8-D's five F − O, only if run | descriptive |
| T2 | Q_ann, Q_sh (SD-1) | the bridge |

Everything else is descriptive and labelled so: R-S1's and E1-S's families FS-R, FS-Sh, FS-M (the five Δ annual-return, Sharpe and MDD tests, exact sign-flip over 2^n patterns of n pairs) and FS-N (the five one-sided ΔSharpe tests of the same-close arm's seed-averaged series against 1/N on F_21S); E1-L's family L; every replay and control of §5.4 and SD-10; E8-B; E11; the E2 quantiles; T3; and every comparison between agents (unpaired, Welch, exploratory, because A2C is a special case of PPO and DDPG of TD3 under SB3). The exploratory rankings of §4 use the four-cell partition of SD-6 per pair on Welch 95% intervals and take the lowest pair result; they are printed, never entered as verdicts. Holm is conservative for correlated members, and the report says so.

**SD-4. Statistics over dates (market noise).**

- (a) *ΔSharpe against a baseline* (B1, S1, B2, FS-N): the seed-averaged daily series (the cross-seed mean of daily returns) against the baseline, one-sided, by the studentised circular block bootstrap of A0's registration (`reports/NEW-ID/a0-registration.md`: the block-mean estimator of Ψ inside every resample; Politis–White block length with Patton's correction on the linearised series, rounded half up; B = 20,000; generator seed 0, seed 1 as a stability run), exactly as that registration fixes it in its §7.2. The studentisation there is that block-mean estimator at the series' own block length, recomputed in every resample, so no HAC kernel or bandwidth is left to choose, and no addendum may change it. The per-seed mean of ΔSharpe is printed beside it, with R1's joint-date resampling (`paired_difference` in `reports/r1-finrl-ensemble/evidence/l2.py`: a stationary bootstrap with mean block round(n^(1/3)), 8 on 504 returns and 10 on 1,130, one index set for every seed and the baseline, 10,000 resamples, generator seed 0, percentile interval).
- (b) *Time interval of F − O* (condition T of SD-6; SD-8): θ = the mean over seeds of the per-seed contrast of SD-7. A stationary bootstrap of the retrained dates only (E1: the 253 returns of 2020; E8: the 1,003 returns of slices 2–5, resampled within each slice), one index set per resample applied to every seed and both arms. Mean block from Politis–White with Patton's correction on the seed-mean daily log-return difference over that span, rounded half up, at least 1. Studentised by the Newey–West SE of its sum with the lag rule of `rl/bench/scoring.py`, recomputed in each resample. B = 20,000, generator seed 0. With t̂ = θ̂/SE and t*_b = (θ*_b − θ̂)/SE*_b, the one-sided p in c's direction is (1 + #{b : t*_b ≥ t̂})/(1 + B) for c > 0, and the mirror for c < 0; the 90% interval of SD-8 is [θ̂ − q₀.₉₅ · SE, θ̂ − q₀.₀₅ · SE], q the quantiles of t* [INFERENCE: the standard studentised-bootstrap p and interval, written out here so that no choice is left to the scorer].
- (c) *Block grid*, a sensitivity that decides nothing, for every stage-2 bootstrap: {1, 5, 10, 21, 42, 63}.
- (d) SciPy, version [SCIPY-VERSION], is pinned in `requirements.txt` in the scorer's pull request, before any fit.
- *Risk-free rate.* rf = 0 everywhere, as v1. For E8, Sharpe is also reported in excess of DTB3 on a cash-credited series: daily cash rebuilt from `executions.csv` and F_8L, credited at DTB3 as a zero-fit overlay; the mean cash share per arm and year is printed.
- *Seed noise* is named separately from market noise: the seed-level t interval covers training noise on one market path; the bootstraps above cover the path. A Friedman seed-effect diagnostic is printed for every O arm.

**SD-5. Level cells** (§4's 36 cells; the same rule gives the sensitivity symbols of R-S1 and E1-S). For n per-seed values with mean m̄ and sd s, the 95% prediction interval for one run is PI = m̄ ± t₀.₉₇₅,ₙ₋₁ · s · √(1 + 1/n) (2.145 s at n = 20). v1's printed value is used as written (55.51, not 55.512); annual return is annualised at 252/505 to match v1. "Inside" means L ≤ v1's value ≤ U, with the interval at full precision. The one exception to the printed value is C-70's drawdown, tested at the stored −27.696%, because the printed −33.52% is a copy error that dates from 2021; the position of −33.52% is printed beside it. Where a verdict would differ between v1's printed value and the stored 2021 value, both are reported and the printed value decides. The favourable side is higher for return, Sharpe and alpha, shallower for MDD; beta has none.

- **✗** v1's value lies outside PI on the favourable side *and* beyond every seed on that side (for beta: outside PI on either side and beyond every seed on that side).
- **✅** v1's value lies inside PI, *and* the arm's B1 member rejects after Holm, *and* the per-seed mean ΔSharpe against 1/N has a 95% joint-date interval above 0. The same for every cell, drawdown and beta included.
- **◐** otherwise. A risk cell (MDD, beta) inside PI without the edge is printed "◐ consistent".
- **?** fewer than 10 seeds of the cell finished, or a gate failed for its file.

Printed beside every symbol: the one-sided predictive p and its Holm adjustment over the 36 cells; the empirical quantile of v1's value among the seeds; the lab-rule symbol (✗ if no seed reaches v1's value); the log-scale PI; and the symbol on the replay that matches v1's procedure (R-cash for F rows; R-eval for A2C, PPO and SAC; R-eval × R-cash for retrained A2C, PPO and SAC). Where that replay's symbol differs, the cell is labelled "boundary-sensitive" or "evaluation-sensitive" and the claim's verdict under each procedure is stated; the registered verdict stays the primary arm's. A ✗ whose adjusted p is 0.05 or above is worded "above the interval for this cell, not after adjustment over the 36 cells". For C-69 the bounds of SD-11 are printed, and one of three sentences fixed now: "lies above the 95% interval for a single run" (✗); "lies above the 95% interval for a single run but was reached by at least one of the 20 seeds" (◐); or "lies inside the 95% interval for a single run, which does not restore it: it was obtained after a test-window change".

**SD-6. Signed retraining claims**, one partition at L2 and L3. c is v1's claimed change in the window's unit (SD-7); Δ̂ the mean over seeds of the per-seed contrast; I its 95% seed t interval.

- Z: the Holm-adjusted two-sided paired-t p in R1 (L2) or R2 (L3) is below 0.05 and Δ̂ has c's sign.
- V: c lies in I.
- T: the one-sided SD-4(b) p in c's direction is below 0.05.

| Condition | Verdict |
| --- | --- |
| Z ∧ V ∧ T | ✅ |
| Z without (V ∧ T) | ◐, sub-labelled "exceeds" (I wholly beyond c), "smaller" (I between 0 and c) or "time significance lost" (V without T) |
| ¬Z ∧ ¬V | ✗ "size not supported", whatever the sign of Δ̂ |
| ¬Z ∧ V | ?, with the realised MDE printed |

*Nulls.* Whenever Z fails, the agent's result is a **bounded null** if its 90% seed interval lies inside ± the registered MDE at Holm's first step (§9), and an **unbounded null** otherwise; the achieved equivalence bound m* (the smallest m whose 90% interval lies inside ±m) is printed. The lab-rule symbol is printed beside: ✅ or ◐ by the lab's text, and ✗ if no seed's contrast reaches c in c's direction. Each verdict carries the agent's SD-10 label and the support diagnostic.

**SD-7. Estimands and units.**

- *Metrics*, from daily account values V_0..V_n (n = 504 returns on 2019–2020, 1,130 on E8's window), rf 0: annual return (V_n/V_0)^(252/n) − 1 (`rl/trade/metrics.py`; at 252/505 for level cells, SD-5); Sharpe √252 · mean(r)/sd(r, ddof 1); maximum drawdown min_t V_t / max_{u≤t} V_u − 1; cumulative return V_n/V_0 − 1; beta Cov/Var against SPY total return; alpha compounded, (1 + α_d)^252 − 1, as v1's empyrical 0.5.5 computed it, and linear, α_d × 252, as `rl/bench/scoring.py`; per slice, the same on the slice's returns.
- *E1:* the per-seed F − O in 2019–2020 annual return (252/504), v1's own metric; printed beside it in log points per retrained year, 100 · (252/253) · ln(V_F/V_O) at 2020-12-31. v1's c: A2C +9.36, PPO +4.27, SAC +1.49, DDPG −25.69, TD3 −0.11 pp.
- *E8:* the per-seed annualised log-return difference over the four retrained years, d_s = 100 · (252/1,003) · ln(V_F/V_O) at 2025-12-31. Slice 1 is shared, so this is the whole difference. The CAGR difference over the window is printed beside it.
- *v1's c in E8's unit:* c_L = 100 · (252/253) · ln((1 + cum_F)/(1 + cum_O)) from v1's printed cumulative returns, assuming all of v1's two-year difference arose in its retrained year at a constant daily rate: A2C +14.94, PPO +6.55, SAC +2.14, DDPG −36.03, TD3 −0.16. v1's retrained 2019 half was a second unseeded fit, so this attributes part of a draw difference to retraining and is an upper reading of v1's per-year claim. The direction-only reading (Z alone) is printed beside every L3 verdict.
- *Estimands named per cell.* A level cell is the per-seed distribution: what one trained agent delivers. A comparison with a baseline uses the seed-averaged daily series, an equal-weight ensemble of the seeds, as the protocol asks (`.plan/lab-protocol.md`, Statistics), and SD-5's ✅ also asks the per-seed mean for an edge. The retraining contrast is the per-seed paired difference.

**SD-8. TD3, "essentially unchanged"** (C-84's TD3 part; C-87; C-91's stability part). Two one-sided tests with margin m = SAC's claimed change in the window's unit: ±1.49 pp on E1, ±2.14 log points a year on E8. ✅ if the 90% seed interval and the 90% SD-4(b) interval both lie inside (−m, m); ✗ if TD3's R1/R2 test rejects after Holm and the 95% seed interval lies wholly outside [−m, m]; ? otherwise. m* is printed. The expected verdict on both windows is ?, stated now (§9). [REF:equivalence] is the method's reference, added to the bibliography through its verification process before the merge.

**SD-9. Composite C-08**, at L2 and at L3 separately: ✅ only if all five parts are ✅; ✗ if any part is ✗; ? if none is ✗ and at least one is ?; ◐ otherwise. It cannot be ✅, because its TD3 part cannot be (SD-8). The five parts are printed beside it.

**SD-10. Controls of learning, divergence and support** (zero fits; E1, E1-10k, E8 and the R-S1 base).

- **R-init:** each agent's network at its seed-s initialisation, no gradient step, evaluated deterministically on the same file and window.
- **R-1N-env:** a scripted policy that trades toward equal dollar weights subject to hmax, integer shares, fees and next-open fills, beside the frictionless 1/N.
- **R-max:** §5.4.
- *Per slice and arm:* the action-agreement rate of F and O (share of ticker-sessions with the same sign of executed shares), the L1 distance between their portfolio weights, the share of actions with |a| ≥ 0.99, the AMZN+NVDA weight and the cash share.
- *Support:* per fit, ticker and slice, the share of trading-day values of each price-unit feature above the maximum of that fit's training frame. Printed beside every F − O.
- **Registered reading.** Per agent, O − R-init paired by seed, in SD-7's unit over the whole window: **"learned"** if its 95% seed interval excludes 0; **"indistinguishable from initialisation"** if its 90% interval lies inside ± the agent's registered retraining MDE at Holm's first step (R1's for E1, R2's for E8); **"unresolved"** otherwise. Each F − O verdict carries its agent's label. The general sentence of v3 about retraining names only "learned" agents; if none is, it reads "retraining of policies not distinguishable from their initialisation".

**SD-11. One trial ledger** (every deflated Sharpe, best-of-k and selection statement cites it).

- DDPG trained-once configurations scored on 2019–2020: 4 valid (`c31b3c8`, `7d56c53`, `ea8ef30`, `848a611`) and 1 artefact (`3b608ce`).
- Trained-once test-window trials of the main notebook: six sessions plus an 80-step SAC trial.
- Agent × configuration trained-once results: 21 (20 valid plus the 80-step SAC). All distinct results scored on the window: 46 (21 trained once, 23 rolling, 2 LSTM). Rolling schemes: 4 (24 monthly, 8 quarterly, 4 half-year and 2 yearly slices). LSTM configurations printed: at least 42.
- *Deflated Sharpe:* per row N = that agent's configurations scored on the window (DDPG 4); headline N = 21 trained once and 46 in all; always labelled "against zero", with the probabilistic Sharpe ratio and the minimum track record length against the benchmark's Sharpe beside it (1/N 1.1049 in R0 B); without v1's daily returns these ignore the correlation with the benchmark. The stage-2 arms' own deflated Sharpe counts the lab's arms: E1 13, E8 10, with V the ddof-1 variance of those arms' per-period Sharpe ratios floored at 1/n, the leaderboard's rule (1/504 on E1, 1/1,130 on E8); where the floor binds, the report says that V is then the IID sampling variance, not a search dispersion.
- *Best-of-k for C-69:* k = 4 and 5 (DDPG's valid configurations, and with the artefact session): the 55.51% value is compared with m̄ + c_k · s, c₄ = 2.810 and c₅ = 2.912 at 20 seeds (Appendix A.4), and with the empirical quantile of 55.51% among maxima of k draws resampled from E1-10k's 20 DDPG seeds (B = 20,000, generator seed 0).

**SD-12. One laptop queue and one stopping rule.**

1. E3-0 (and E3-0P if triggered);
2. E1: the determinism check, block 1, block 2, replays and controls;
3. E1-10k: block 1, block 2, replays and controls, R-S1;
4. E8 block 1; 5. E8 block 2; 6. E8-B;
7. the optional items in this order, each started only if every item ahead of it has finished and the date is no later than 2027-02-01: E1-S training arm → E1-L → E11 → E8-10k → E8-D.

Within an experiment, seeds 0–9 run before 10–19. E2 (Actions) and E4 (no fits) run in parallel. **Registered cut-off 2027-02-07**, blind to results: an unfinished block is dropped by date; if block 1 of E1 or E8 is unfinished, that experiment is not scored and its `claims.json` entries keep null verdicts; if E1-10k's block 1 is unfinished, E1-10k is reported as registered and not run, its entries keep null verdicts, and its three B1 and S1 members count at p = 1; if E1's or E1-10k's block 2 is unfinished, it is scored on seeds 0–9 with the 10-seed MDEs and PI factor of §9 and the finished block-2 runs are reported as unscored; if E8's block 2 is unfinished, the 10-seed fallback applies. An optional item unfinished at the cut-off follows its row in §5.6 (E1-L, the E1-S training arm); E11, E8-10k and E8-D are then reported as started and not finished, and their runs stay unread [INFERENCE: their specifications give no partial rule]. Each is a declared deviation (Lakens, 2024, "When and How to Deviate From a Preregistration", doi:10.1525/collabra.117094). The scorer runs **once**, after every planned run or the cut-off, and refuses earlier unless `--cutoff-passed` is given after 2027-02-07. No interim look: nobody opens a run directory, an account value, a log or a plot before the scorer runs. That last control rests on conduct, and the report says so.

## 7. Claim-by-claim map

| `claims.json` ids | Experiment, level | Rule | Notes |
| --- | --- | --- | --- |
| `a2c-once-*`, `ppo-once-*` (6) | E1-O, L2 | SD-5 | R-eval symbol beside; E1-L clause appended if E1-L runs |
| `*-retrained-*` (15) | E1-F, L2 | SD-5 | R-cash (and R-eval × R-cash for A2C, PPO, SAC) symbol beside; DDPG MDD at the stored −27.696% |
| `ddpg-once-*`, `td3-once-*`, `sac-once-*` (15) | E1-10k, L2 | SD-5; SD-11 for C-69 | SAC: R-eval beside; alpha and beta from E4; R-S1's symbol and label beside (below) |
| `*-retraining-gain-*`, `ddpg-retraining-loss-*` (8) | E1 (L2), E8 (L3) | SD-6, SD-7 | SD-10 label and support beside; E8: E8-B label beside for A2C and PPO |
| `td3-retraining-unchanged-*` (2) | E1, E8 | SD-8 | also decides C-87 and C-91's stability part |
| `retraining-composite-*` (2) | E1, E8 | SD-9 | – |

No entry: E3-0 (the bridge), R-S1 and every E1-S symbol (report and `evidence/` only), E1-L, E8-B, E4's own tables, E2, E11, E8-10k, E8-D, E8-P, the exploratory rankings and the status rows of §4. Verdicts of E1-10k and E1-O supersede R0's post hoc verdicts as the L2 test of C-05, C-07 and C-65 to C-73 in stage 2; R0's verdicts, `preregistration.md` and `claims.json` are not edited, and each superseding note names the R0 claim id it replaces (`ddpg-annual-return`, `ddpg-sharpe`, `td3-sharpe`, `sac-sharpe`, `ppo-sharpe`, `a2c-sharpe`).

**R-S1 labels** (descriptive, printed with the level cells of E1-O's A2C and PPO and E1-10k's three rows). On the 20 paired seeds: an outcome class per agent and metric, **raised** or **lowered** if the 95% seed interval of e excludes 0 on that side and the Holm-adjusted sign-flip p in FS-R (FS-Sh, FS-M) is below 0.05 (for MDD: shallower or deeper), **not detected** otherwise, **?** with fewer than 16 complete pairs. Symbols by SD-5 on R-S1 and on E1-base, both at the 20 seeds, with FS-N as the edge for R-S1. A cell is **fill-robust** if the two symbols agree; **fill-sensitive** if they differ and the class is raised or lowered; **symbol unstable** if they differ and the class is not detected or ?. For C-69 one of the fixed sentences is printed: "at v1's buffer and with v1's same-close fills, 20 seeds of trained-once DDPG include 55.51% within the range of a single run; under next-open fills they <do | do not>", or "… 55.51% lies above the range of a single run …; v1's fill convention does not account for the headline at L2", each ending "at L2, HEAD's environment", with the share of the gap the fills could explain, Δ̂/(55.51 − mean(E1-base, DDPG)), printed only if the denominator is positive.

## 8. Predictions

Written before any run, so that a surprise is visible. They are expectations, not verdict rules [INFERENCE throughout]. Every reason rests on results already seen on 2019–2020 (§3), so the predictions for that window are not independent of the data.

| # | Prediction | Reason |
| --- | --- | --- |
| a | E3-0: T0 passes on both same-day files, and the repeat download is byte-identical; T2 rejects nothing, with the pooled shift in annual return between −4 and +2 pp, weakly negative (low confidence); each agent's rung-0 seed sd of annual return is within a factor of 2 of R0 B's (6.47 / 7.92 / 8.34 / 12.27 / 7.00 pp); no agent's seed-averaged Sharpe beats 1/N at one-sided p < 0.05; 0P is not triggered; both R-det replicates are identical to their first runs; T1 fails for at least 20 of 25 runs, first on 2019-01-03; T3's 90% intervals lie inside ±7.5 pp and ±0.18 (low confidence) | the only differing input is the price levels; 1/N is invariant to a per-ticker scale; the 100-each basket returned about 0.9 pp a year less at HEAD's levels than at R0's; the pooled shift's SE at R0 B's sds is 2.45 pp |
| b | DDPG's 55.51% is ✗ under SD-5 in E1-10k, with moderate confidence; the empirical quantile of 55.51% among the 20 DDPG seeds is 1 | once σ's uncertainty is counted, P(✗) is 0.702 at R0 B's mean and 0.383 if DDPG's mean sits at the 100-each basket's 38.21% |
| c | v1's A2C and PPO Sharpe values (0.82, 1.09) lie inside their prediction intervals; every E1 annual-return and Sharpe cell lies inside its interval (◐) | each lies inside R0 B's mean ± 2.145 sd |
| d | No O or F arm beats 1/N in B1 or B2 after Holm; none of E1-10k's beats SPY in S1 | R0's smallest one-sided p against 1/N was 0.133; no benchmark seed beat 1/N at 10 bp |
| e | E1's DDPG part of C-84 is ✗ "size not supported"; its 95% interval excludes −25.69 pp | v1's change mixes a buffer change with an unseeded draw; the planning half-width is 3.63 pp |
| f | In E1 and in E8, \|Δ̂\| is below the registered MDE at Holm's first step for at least four of five agents (E8: 5.07 / 5.93 / 5.83 / 9.20 / 6.10 log points a year); no directional prior | one refit adds one year to a 4,779-session window (E1) or 2.4–16.3% more sessions (E8) with the same budget |
| g | R-S1: same-close fills raise the trained-once mean return relative to next-open fills, low confidence; its 95% intervals are narrower than a two-arm contrast's | same-close execution is reported as a weak inflator in most settings (Zhang, Li, Peng and Chen, 2026, arXiv:2605.23959); a replay holds the policy fixed |
| h | If E1-L runs, the HEAD basis lowers the agent-averaged trained-once return: −11.09 pp ≤ Δ̄ < 0, and each agent's Δ_a < 0; in every agent E1-O's 2019 AMZN+NVDA weight exceeds E1-L's and its median first session with an NVDA position of at least $50,000 comes earlier; no direction for Sharpe, MDD or ΔSharpe against 1/N; 1/N is identical on both files within 1e-9 | the 100-each baskets differ by 11.09 pp a year (504 returns); at 2021 levels one session of maximal buying reaches a 1/N stake in AMZN and four in NVDA, against 7 and 124 on the HEAD basis; a trained policy is not an always-buy policy |
| i | In E2, 55.51% lies above the median of the DDPG O-10k replicates, and v1's other trained-once cells lie inside the replicates' 5–95% range | a selection made on one unseeded draw regresses on fresh draws |
| j | At least one agent's E1 O arm is not labelled "learned" under SD-10, low confidence | barely trained policies earned 5–38% on this window in 2021 |
| k | E8-B's F − O for A2C and PPO lies inside E8's 95% seed interval for the same agents and seeds, low confidence | the levels act on the cap, which both arms share; against this, raw price levels also enter the observation, which a refit trained on more data reads differently |
| l | E1: the determinism check passes for all five agents and T-5 passes for every seed; R-eval reproduces deterministic values exactly for DDPG and TD3 | features are causal on this path; TD3's policy ignores `deterministic` in SB3 2.9 |
| m | E1: A2C's part is ✗ "size not supported"; PPO's is ✗ (probability 0.687) or ? (0.308); SAC's is ? (0.882); TD3's is ?; C-08's composite is ✗ at L2 | §9 and the cell probabilities of Appendix A.2 |
| n | E1-10k: C-69 Sharpe 1.38 inside its interval (◐); C-69 MDD −33.52% inside or below it, never above; C-71 and C-73 cells all inside; DDPG's seed-mean annual return between 24% and 40%; each agent's seed sd of annual return in [5, 13] pp | R0 B: DDPG Sharpe mean 1.063, sd 0.175; TD3 28.75% ± 12.27; SAC 38.52% ± 7.00 |
| o | E1-10k: the buffer effect (E1-10k − E1-O) is below the 80%-power effect for all three agents (DDPG 7.58, TD3 11.16, SAC 6.37 pp); no direction predicted | no valid 2021 trained-once DDPG at 100000 exists to estimate it |
| p | E8: DDPG's verdict is not ✅ and its 95% seed interval excludes −36.03; TD3's equivalence is ?; the O arm's seed sd is higher for TD3 than for DDPG; R-fee raises every off-policy arm's ΔSharpe against 1/N; G4 holds on all 1,131 dates; G1 passes and G2 fits within 1e-6 | E8 holds the buffer at 100000 in both arms; about 75 seeds would be needed for TD3; turnover of 98.7× to 122.8× a year on the benchmark task |
| q | No prediction about the sign of R-cash against F, of sampled against deterministic evaluation for A2C, PPO and SAC, or of the training term against the evaluation term of the fill effect | no committed record bears on them |
| r | E1: R-fee (0 bp) raises every arm's mean annual return and moves F − O by less than its MDE; R-max has a higher annual return than 1/N at 2021 levels | fees are a bill on turnover that both arms pay at similar rates; at 2021 levels the cap tilts an accumulated basket toward high-priced names (the 100-each basket 91.26% against 65.33% for 1/N) |
| s | E1-10k: DDPG's alpha cell shares C-69's annual-return symbol, and TD3's 0.18 and SAC's 0.15 lie inside their intervals; the three betas lie inside (low confidence); in the exploratory rankings, "DDPG highest annual return" is "size not supported" against TD3 and SAC, and TD3's and SAC's MDD are shallower than DDPG's by less than v1's 8.28 and 9.33 pp, or not at all | alpha moves with excess return at betas near 1; no committed beta against SPY exists; in R0, SAC had the highest seed-mean return in A and B; R0 B's MDD means were TD3 −28.25%, SAC −26.98%, DDPG −27.82% |
| t | If the E1-S training arm runs: FS-P is positive (low confidence); FS-R rejects nothing and at least four agents' 95% intervals contain 0; no level cell is labelled "fill-sensitive"; 55.51% lies above E1-S DDPG's 10-seed interval (low to moderate confidence) | as (g); the 10-seed MDEs are 9.11–17.28 pp; with no fill effect the planning probability of any "fill-sensitive" label is 0.013 |

## 9. Smallest detectable effects

Planning values come from R0 B's committed per-seed records (`.plan/lab-protocol.md`, Statistics), whose configuration differs from these experiments' (VecNormalize, 80k steps, per-step updates, R0's levels). They fix the registration's planning statements; the report prints the realised MDE from each experiment's own sd beside every "not detected". Derivations are in Appendix A.

**E1, F − O in annual return, 20 seeds, paired t, two-sided, 80% power:**

| | A2C | PPO | DDPG | TD3 | SAC |
| --- | --- | --- | --- | --- | --- |
| Null sd of per-seed F − O, pp | 6.26 | 7.40 | 7.75 | 12.44 | 8.61 |
| MDE at α 0.05 (Holm's last bar), pp | 4.13 | 4.88 | 5.12 | 8.22 | 5.69 |
| MDE at α 0.01 (Holm's first bar), pp | 5.25 | 6.20 | 6.50 | 10.43 | 7.22 |
| MDE, 10 seeds (fallback), α 0.01, pp | 8.34 | 9.86 | 10.32 | 16.57 | 11.47 |
| 95% seed-interval half-width, pp | 2.93 | 3.46 | 3.63 | 5.82 | 4.03 |
| v1's c, pp | +9.36 | +4.27 | −25.69 | −0.11 | +1.49 |
| Resolved at 20 seeds? | yes | not under Holm: P(✅ \| c true) 0.478 | yes | no: TOST needs about 191 seeds | no: P(✅ \| c true) 0.032 |

E1's MDEs are by the exact noncentral t; the 10-seed row, which the cut-off fallback of SD-12 uses, was computed the same way from the null sds above (its pooled counterpart, 11.66 pp at 8.75, is E1's own figure). These probabilities were computed without condition T, so they are upper bounds under SD-6. 40 seeds (+23.21 CPU-h) would lift PPO's chance of a Holm-significant result from 0.503 to 0.874 and resolve nothing else; they are not registered.

**E8, d_s in log points a year (SD-7), on the planning model of Appendix A.3**, by E8's registered formula (t₁₋α/₂,ₙ₋₁ + t₀.₈₀,ₙ₋₁) · sd/√n:

| | A2C | PPO | DDPG | TD3 | SAC |
| --- | --- | --- | --- | --- | --- |
| Planning sd of d_s | 6.09 | 7.13 | 7.00 | 11.06 | 7.33 |
| MDE, 20 seeds, α 0.05 | 4.02 | 4.71 | 4.63 | 7.30 | 4.84 |
| MDE, 20 seeds, α 0.01 (Holm's first step) | 5.07 | 5.93 | 5.83 | 9.20 | 6.10 |
| MDE, 10 seeds (fallback), α 0.01 | 7.96 | 9.32 | 9.16 | 14.45 | 9.59 |
| v1's c_L | +14.94 | +6.55 | −36.03 | −0.16 (TOST ±2.14) | +2.14 |
| Resolved at 20 seeds (α 0.01)? | yes | narrowly | yes | no: about 75 seeds | no |

v1's A2C and DDPG effects are resolved on both windows, PPO's on E8 only, TD3's and SAC's on neither. C-08's composite cannot be ✅ on either window. The exact noncentral t gives slightly larger values (5.11 / 5.98 / 5.87 / 9.27 / 6.15 at 20 seeds and α 0.01); the registered bounds of SD-6 and SD-10 are the table's. The seed-bootstrap MDE the protocol asks for is [MDE-BOOT:E8].

**Level cells (SD-5).** At 20 seeds the registered ✗ needs v1's value about 2.538 seed sd above the true mean for 80% probability: 21.2 pp at R0 B's DDPG sd of 8.34 pp. With σ itself uncertain from five seeds, P(✗) for 55.51% is 0.702 at R0 B's mean (30.62%). The conjoint ✗ caps the false-✗ rate at 1/(n + 1) = 1/21 for any exchangeable seed distribution. At the 10-seed fallback the PI factor is 2.373 and the 80% gap 2.840 sd. Where v1's value lies below the centre of the seed distribution (for example A2C's Sharpe 0.82), ✗ is practically unreachable, and the cell is informative only through the edge condition.

**Edge against 1/N (B1).** On R0 B's five-seed averages the bootstrap SE of ΔSharpe is 0.148 / 0.196 / 0.178 / 0.150 / 0.192 (A2C / PPO / DDPG / TD3 / SAC); the 80%-power one-sided effect is 0.37 / 0.49 / 0.44 / 0.37 / 0.48 at α 0.05 and 0.52 / 0.69 / 0.62 / 0.53 / 0.67 at Holm's first bar over 13 (α 0.00385), against observed R0 B values of −0.111 to +0.220. A ✅ is reachable in principle and not expected (prediction d).

**Bridge (E3-0).** T2 has 80% power against a common shift of 11 pp of annual return in all five agents at R0 B's sds (10 pp by the protocol's bootstrap from R0 B's own values; 13.5–14 pp at the 90% upper bound of those sds), and needs 22–42 pp against a shift in one agent alone. If the true pooled shift is 0, T3's 90% interval falls inside ±7.5 pp with probability 0.822 and inside ±0.18 Sharpe with 0.809.

**R-S1.** From the committed proxy for an evaluation-only switch (R0 setup A against B on the same 25 policies; per-agent sd 1.76–5.13 pp), the planning 95% half-width at 20 pairs is 0.82–2.40 pp [INFERENCE: the proxy is likely wide].

**E1-L.** The primary Δ̄ (10 against 20 seeds) has an 80%-power MDE of 4.25 pp (analytic; 4.30 pp by seed bootstrap). Equivalence within ±5 pp is shown with probability 0.91 if Δ̄ = 0.

## 10. Compute

**Basis.** R1's measured probe on this laptop (Apple M5, 10 cores, 32 GiB, one thread, at a load average of 28 to 39): A2C 0.74, PPO 0.65 and DDPG 6.5 ms per step, i.e. 74 / 65 / 650 CPU-s per 100k-step fit (`reports/r1-finrl-ensemble/preregistration.md`, §9). TD3 and SAC are priced at DDPG's rate [INFERENCE; benchmark sweeps show SAC at 4.09–7.49 ms per step]. Wall time is 2–4× the 8-worker figure under the contention R1 recorded. **P5**, a throughput probe of TD3 and SAC on synthetic prices with the 321-number state, alone and at 8 concurrent processes, runs before E1's block 1 and changes only the wall-time forecast [P5:RATES]; it never reads a registered file.

| Item | Fits | CPU-h | Status |
| --- | --- | --- | --- |
| E3-0 (25 + R-det 2) | 27 | 2.48 | core, gate |
| E1 (200 + determinism 5) | 205 | 23.79 | core |
| E1-10k | 60 | 10.83 | core |
| E8 (500 + determinism 2) | 502 | 58.23 (fallback 252 fits, 29.21) | core |
| E8-B | 100 | 1.93 | core |
| **Core** | **894** | **97.27**: 12.2 h on 8 workers, 24.3–48.6 h at 2–4× | from 2027-01-16 |
| E1-S training arm | 50 | 5.80 | optional |
| E1-L (50 + determinism 2) | 52 | 6.00 | optional |
| E11 | 10 | 7.22 | optional |
| E8-10k | 30 | 5.42 | optional |
| E8-D | 250 | 29.01 (lower bound; SB3's default batch is 256) | optional |
| **Optional** | **392** | **53.46** | by the date rule |
| **All on the laptop** | **1,286** | **150.73**: 18.8 h on 8 workers, 37.7–75.4 h at 2–4× | – |
| E3-0P | 25 | 2.32 | only if triggered |
| E2 | 150 + 10 | 19.22 at R1's rates; off the laptop | GitHub Actions |
| E8-P | 100 | 11.6 | registered only |
| R-S1, every replay and control, E4, scoring | 0 | inference only; scoring at B = 20,000 about an hour [INFERENCE] | – |

Totals are from the unrounded per-item figures. If TD3 and SAC each cost twice DDPG's rate, E8's 500 fits rise from 58.03 to 94.14 CPU-h (the two determinism fits excluded). Memory: an off-policy buffer of 100,000 transitions of 321 float32 values, with next observations, is about 257–266 MB per process (about 2.1 GB at 8 workers); E8-D's 1,000,000-transition buffers are about 2.57 GB each, hence at most six concurrent E8-D jobs. Every L2 and L3 run is on the laptop, so the bridge, E1 and E8 share one platform; runs are never split across machines. GitHub Actions runs only the CI tests and E2.

## 11. Deviations, declared now

**From v1's 2021 setup** (every stage-2 arm unless stated): next-open fills, the lab's L2 rule (same-close only in R-S1, R-S-F and the E1-S training arm); HEAD's environment accounting instead of the 2021 defects; deterministic evaluation (sampled actions as R-eval); seeds 0–19 instead of unseeded runs; SB3 2.9 with explicit kwargs instead of SB3 0.11.0a4; buffer 100000 in the trained-once arms of E1 and E8 (10000 in E1-10k and E8-10k); holdings carried at slice boundaries (the cash restart as R-cash); price levels rebuilt from a 2026–2027 download (F_21, F_8L), with T corrected while its defect is present; O/H/L carrying the close's factor rather than 2021's split-only O/H/L, which reaches CCI, DX and the fill prices; warm-up rows filled forward per ticker, then with 0; `terminated=True` at the end of the data, frozen, which matches SB3 0.11's off-policy behaviour [INFERENCE]; one slice length, yearly, which v1 did not state; E8's window, F_8L's levels and its 1/N comparison conditional on the cap regime. The back-adjustment of F_21 puts dividends paid after each arm's training end into a per-ticker level constant; returns are unaffected, and the channel is shared by both arms and by v1's own 2021 basis. It is declared, not repaired.

**From the lab protocol's verdict table and statistics** (`.plan/lab-protocol.md`, Verdicts and Statistics):

1. Level cells use SD-5's prediction interval with a conjoint ✗, not "no seed reaches the claimed value" alone; the lab's condition is kept as a necessary part of the registered ✗, and the lab symbol is printed beside every verdict.
2. The ✅ edge is Holm-adjusted within B1, and also needs a per-seed-mean edge; the protocol states bootstrap p < 0.05 without adjustment.
3. Signed retraining claims use SD-6's partition instead of the protocol's table: ✗ means "size not supported" (no Holm-significant change in c's direction, and c outside the seed interval), not "opposite direction, or no seed reaches the claimed value"; "exceeds" is ◐; ✅ also needs the time condition T.
4. TD3's claim uses an equivalence test (SD-8).
5. E3-0's T2 and the families FS-R, FS-Sh, FS-M take the seed as the unit; the protocol's paired stationary bootstrap over dates is computed and printed beside them.
6. E1-L's date interval is a percentile interval, not studentised; it decides nothing.
7. E2's replicates are seeded.
8. R1 and R5 decided their verdicts on unadjusted p and printed Holm beside; this registration decides on Holm-adjusted p within its families.
9. The smallest detectable effects of §9 come from models (the exact noncentral t for E1 and E1-10k, E8's two-quantile formula, a normal simulation for E3-0); the protocol asks for a bootstrap figure, which §9 gives for E3-0 and E1-L, and for E8 as [MDE-BOOT:E8].

Anything added after the first run is listed in the report under "Deviations", with its date and reason; the registered analysis is still run and reported first (Lakens, 2024).

## 12. When a run is void, and what happens instead

| Condition | Consequence |
| --- | --- |
| E3-0 ends in G0 or G3 | E1, E1-10k, E8 and E8-B do not run; they resume only under a registered addendum. v3 reports why |
| E3-0 ends in G? | they wait for the addendum SD-1 names |
| A data gate of §5.2 fails | the affected runs stop; no substitution of data, tickers, dates or source |
| Any fit runs from a commit not on `main`, from a dirty tree, from a commit without the registration, the code of §13 or the merged `t0.json`, or before the addendum of §13 has merged | that run is void and is rerun with the same seed; all void runs are listed |
| Installed versions differ from the lock; a thread variable is not 1; a price file's hash at job start differs from its record; a run's `run_config.json` differs from the registered kwargs, flags, data hash or commit; a DDPG/TD3 update count is off by more than one episode | that run is void and is rerun with the same seed |
| The engine, env, agents, driver or data change on `main` after the first fit of any stage-2 arm | every affected run of every arm restarts, so that paired arms share one engine; the change is reported |
| Runs of one experiment are split across machines | void; repeated on the laptop |
| A look-ahead test (T-3, T-3r) or the prefix check T-5 fails on the real file | every E1 run is void; the code is fixed and all runs repeated |
| A job crashes or times out | rerun with the same seed and reported, never replaced by another seed (E8: at most two reruns, then the seed is dropped from both arms of that agent) |
| Two same-seed fits differ (T-1, R-det, E8's duplicates) | not void and no change of design: the report states that same-seed reproduction is distributional on this platform, that common random numbers then hold only for the initialisation, and that a crash rerun is a new draw |
| G4 fails | not void: the registered O account stays the assemble replay; the largest difference is reported and the cause investigated after scoring |
| The scorer runs, or a result file, log or plot is opened, before every planned run has finished and before the cut-off | the affected analysis is reported as post hoc throughout, with the date and what was seen; the verdict rules do not change. For E3-0 the bridge is void instead and repeated in full under an addendum (2.48 CPU-h) |
| A file on the training path (`rl/`, `main.py`, `requirements.txt`) differs between `e965b20` and E3-0's first fit | each changed hunk is classified and the list attached to E3-0's run record; a hunk that changes `--mode train` for a given price file voids the bridge comparison unless a registered addendum declares it |
| A paired arm's commit differs from its base arm's (R-S1, E1-S, E1-L) | void; rerun on the base arm's commit |
| The cut-off is reached | SD-12 |
| The scorer is found wrong after it has run | fixed only with a failing-then-passing synthetic test; both outputs kept; listed under Deviations |

## 13. Prerequisites: code and data that do not exist yet

Each item is its own pull request, merged after this registration and before the first fit it serves (`.plan/lab-protocol.md`, Pre-registration). None changes a rule of §6. If an item is not on `main` before its experiment's place in the queue, the claims that need it are reported as not tested and listed.

1. **Walk-forward driver** for all five agents, split into a fit-only and a trade-only step (`run_walk_forward` or a generalised `DRLEnsembleAgent`): slice settings, carry and cash boundary rules, `reuse_first_from` for slice 1, stitched accounts, per-slice directories, `last_state` at each boundary; the assemble step and G4 for E8.
2. **CLI switches**: `--model-kwargs` (JSON, with `[1, "episode"]` parsed to a tuple), an evaluation switch (`--eval-sampled`; `TrainConfig.deterministic_eval`), and `--no-run-stats` (account, action and execution files but no performance table, `perf_stats.csv` or plot). `run_config.json` gains the commit, package versions, data hash, boundary, slice starts, `num_timesteps`, the gradient-update count, the number of training episodes, and CPU and wall seconds.
3. **Collector and paired scorer**, from R1's `l2_runs.py` and `l2.py`: SD-1's T0/T2/T3 (porting the planning script, in the private notes, which are not in the repository, that reproduces R0 A and B within 0.00005), SD-4's bootstraps, SD-5 to SD-9, SD-11's columns, alpha in both conventions with Newey–West and fixed-b columns, per-slice output, the Friedman diagnostic, a guard that refuses to score before every planned run exists or the cut-off has passed, and SciPy pinned in the same pull request.
4. **Price-file builders and gates**: the F_U/F_H and F_8 downloads with hashes and `retrieved_at`; `levels.py` (T branch, k, anchor check read through `git show`, split rule; it exits non-zero on any failure and then writes nothing); the same-close transform with gate T-S; the F_8 and F_8L builders with G1–G3; `e1l.csv` with L0. The 20 registered constants [K21] are committed with the anchor check.
5. **Replays** (`replays.py`): R-cash, R-eval (and R-eval × R-cash), R-fee, R-max, R-S1, R-S-F, R-S2.
6. **Controls** of SD-10: R-init, R-1N-env, and the divergence, weight, cash and support diagnostics in the scorer.
7. **E4 fetch** on R1's `fetch_inputs.py` pattern (SPY, `^GSPC`), DTB3 through R1's `l1.py`, and the cash-credit overlay.
8. **Tests**, each in the pull request of the code it tests, on synthetic prices in CI: same-seed determinism and prefix identity of `run_training` (untested at `e965b20`); kwargs reaching the SB3 constructor, with `train_freq` as a tuple; a buffer-only difference (two same-seed fits at buffers 300 and 3000 identical before the smaller fills); the per-episode update count equal to k times the episode length after k episodes, asserted at run time and recorded; no look-ahead (training frames bit-identical whether the file is cut or not); the evaluation switch (DDPG and TD3 sampled = deterministic; sampled SAC reproducible with its seed); the level transform and split rule; the prediction-interval rule (values on L and U count as inside; a seed equal to v1's value is not ✗), the partition, TOST, c_k against simulation, Welch against SciPy, alpha conversions; `--no-run-stats` writes no metric.
9. **Rung-0 scorer, the 0P dividend script** (about 30 lines) and the runner's refusal to start without a passing `t0.json` on `main`.
10. **E2 container**: notebook export in the recorded execution order, the constraints file of §5.5, a replacement downloader declared as a deviation, the rescaler and anchor check, a collector, and a GitHub Actions job file on the `r1-l1.yml` pattern.
11. **The addendum before the first fit** (`reports/NEW-ID/addendum-<date>.md`, its own docs-only pull request): it names the code commit [C:CODE] every run must carry, the data hashes ([HASH:…] in Appendix B), the final interface names, the P5 rates and the plan they imply, and every implementation choice the code had to make; an analytic choice is not among them (SD-4(a)). It states that no result exists, does not edit this file, and changes no claim, threshold, verdict rule, family, arm, seed, window or cut-off.

**Artefacts kept per run.** Committed under `reports/NEW-ID/evidence/<experiment>/`: daily account values, executions as share counts only (no prices), configurations, manifests with hashes, the run venv's `pip freeze`, gate records and `summary.json`. Kept local with hashes and one off-laptop copy: models, normalisation files, `last_state.csv` (it holds vendor closes) and logs.

**Risks recorded now.**

- *The bridge or a data gate fails.* The stage-2 runs stop; stage 1 is unaffected; v3 says what failed.
- *Yahoo changes its API or revises 2000–2020 history before the January download.* The download fallback of §5.2 is fixed; a non-constant revision stops the runs at T0 or at the constancy check, and no fallback file is registered.
- *The laptop is not free on 2027-01-16* (R1's data or R5's L2 slips). The cut-off and the fallbacks of SD-12 decide what is dropped, by date.
- *Off-policy fits run slower than the probe.* P5 replaces the estimate; at twice DDPG's rate E8's 500 fits take 94.14 CPU-h, still inside the run window but late in the queue.
- *The 2021 container does not build.* E2 is not a gate.
- *A result is seen before the scorer runs.* SD-12's controls; a breach is handled by §12.
- *FRED's terms for DTB3 are unread.* The series is hashed and no T-bill-derived value is published until the owner has read them.

## 14. Schedule and authors

| Date | Step |
| --- | --- |
| 2026-12-07 | notice to Xinyi Zhang with this draft and every other P2.6 draft attached |
| 2026-12-21 | this file merged to `main` (after the 14 days); a change to a verdict rule, family or arm during the notice period restarts the 14 days |
| 2026-12-22 → 2027-01-15 | the code of §13, each item in its own pull request; hashed downloads; T0 and E8's gates G1–G3, their records merged before any fit; the addendum of §13 item 11 |
| 2027-01-16 → 01-18 | E3-0 and the P5 probe |
| 2027-01-18 → 02-07 | the queue of SD-12; optional items only if started by 02-01; E4; E2 on Actions. **Cut-off 2027-02-07** |
| 2027-02-08 → 02-21 | the scorer, once; the report and the stage-2 text written |
| 2027-02-22 | second notice to Xinyi Zhang, with the draft report, the evidence and the reproduction commands; 14 days |
| 2027-03-08 | NEW-ID published, with `reply.md` verbatim or "no reply by 2027-03-08"; arXiv v3 posted |
| 2027-03-22 | if NEW-ID is not published, a `decisions.md` line closes P2.6 on stage 1 and stage 2 becomes its own plan item |

If the fallback of `.plan/paper-v2.md` applies, the notice is on 2026-12-14 and this file merges on 2026-12-28; the dates from 2027-01-16 do not move.

Authors of v1: Bicheng Wang (the owner of this repository) and Xinyi Zhang, who gets the notice the protocol gives co-authors of the lab's own work (`.plan/lab-protocol.md`, Authors). Each notice goes to the address printed on v1, which R0's notice used; the send record is kept in `reply.md`. Her reply is printed verbatim, or "no reply by <date>". An error either author finds is fixed and logged under "Corrections" with the date and credit, as the protocol says, before the stage it affects is posted.

## 15. Note: where the specifications and the design disagreed

*Drafting note, removed or shortened before the merge.* The six experiment specifications and the design notes are in the private notes, which are not in the repository. The specifications were checked and then reconciled with the design's shared definitions. Where they disagreed, the design as finalised governs, and this registration follows it. The disagreements, and the open issues of each specification, are carried as follows.

1. **T2's family (E3-0).** Earlier text defined T2 as ten per-agent permutation tests with Holm over ten, which cannot reject (smallest attainable p 2/252 = 0.00794 against Holm's first bar of 0.005). SD-1 uses two omnibus tests; the ten are descriptive.
2. **Level ✗ and ✅ (E1, E1-10k, E1-S).** E1 used the interval alone for ✗ and let MDD cells reach ✅ without an edge; E1-10k let risk cells reach ✅ without an edge; E1-S's symbol used the interval alone. SD-5 applies the conjoint ✗ and the edge condition to every cell.
3. **Signed retraining partition (E1, E8).** E1 had no condition T; E8 counted "exceeds" as ✅ and used T only on its own window. SD-6 needs Z, V and T on both windows, and "exceeds" is ◐.
4. **E8's unit and TD3 margin.** E8 used CAGR over the window with v1's c in CAGR and a ±1.49 pp margin; its predictions E8-a and E8-d were stated in that unit (5.40 / 6.32 / 6.21 / 9.80 / 6.50 pp; 172 seeds for TD3). SD-7 and SD-8 use log points per retrained year with c translated and a ±2.14 margin; §8 restates the predictions in that unit (about 75 seeds for TD3).
5. **E8's price basis.** The design first chose F_8 for E8; E8's specification later moved it to F_8L, and the design adopted that. F_8 serves only E8-B and the passive references. E1-L's decomposition with E8 is dropped.
6. **B1's size (E1-10k).** E1-10k let B1 fall to 10 members if no E1-10k block finished. SD-3 fixes 13, with absent members at p = 1.
7. **R-S1 and the E1-S training arm.** The E1-S specification made a 50-fit training arm at 10 seeds the primary fill estimate; the design makes R-S1 (20 seeds, zero fits) primary and the training arm optional. Its symbols are computed at 20 seeds on R-S1 and on E1-base; ? needs fewer than 16 pairs (its 8-of-10 rule, scaled).
8. **Queue.** The specifications gave two orders (the design's calendar order and its value-per-cost order); E1-S placed itself before E8, and E8's own queue omitted E8-B and E8-D. SD-12 is the single queue.
9. **Fallback price files.** The specifications left open whether the 2026-11-22 download is registered as a dated snapshot. This draft registers none: that file was made outside a registered procedure, and E3-0's specification chooses a fresh download over it for the same reason. The cost is a stop if Yahoo revises 2000–2020 history before the January download.
10. **Rankings (E1-10k).** E1-10k registered ranking verdicts, labelled exploratory. The design lists every comparison between agents as descriptive (SD-3). They are printed and labelled exploratory, with no `claims.json` entry.
11. **Notice dates.** Several specifications scheduled a notice on 2026-12-14 and a merge on 12-16 to 12-18. The design sends one notice on 2026-12-07 and merges on 2026-12-21.
12. **Counts.** The design's early text gave E1 "200 (300 if prefix identity fails)" fits and E3-0 25 fits and 2.32 CPU-h. The registered figures are 205 fits and 23.79 CPU-h for E1 (no slice-1 refit is ever made) and 27 fits and 2.48 CPU-h for E3-0 (with R-det).
13. **A second known-pattern defect.** No correction rule exists for a ticker other than T. This draft registers none: a G2 failure on another ticker stops E8, and E1-L's CMCSA correction is adopted neither for E8 nor for E1-L, because SD-2 corrects T alone. [INFERENCE: the conservative default; the owner may register a rule before the merge.]
14. **Narrower defaults kept** (each specification's own defaults, unless the design changed them): for E3-0, 5 seeds; 0P with D = 2026-10-14; T0 at 1e-5 with T0′; R-det for A2C and DDPG; a fresh download; commit `t0.json` before the first fit; T3 margins ±7.5 pp and ±0.18; ◐ counts as a break; G2 needs the direct contrast. For E1, common random numbers, primary arms with replay labels and a deflated Sharpe with N = 13. For E1-10k, deterministic evaluation decides SAC's row, SciPy is pinned and the 60 account-value series are published. For E1-S, E1-10k as its base and no sampled-evaluation replay R-S3. For E1-L, equal agent weights, two downloads with L0 recording their agreement, and the percentile date interval; its CMCSA correction is not kept. For E8, its defaults except where the design changed them (items 4, 11, 12, 14, 19, 23 above).
15. **Open issues that only the runs, or wording, can close** and that this registration states as limits: R0's 2000–2018 prices cannot be checked (R0's price file is lost); every planning sd comes from R0 B's configuration, so the realised MDE is printed; the seed correlation between arms is unknown and printed after the runs; TD3's and SAC's retraining claims cannot be resolved at any feasible seed count, so C-08 cannot be ✅; PPO is marginal on E1; same-seed determinism on the laptop is unknown until T-1 runs; blinding during the runs rests on conduct; E1 rests on one refit evaluated on one year; the best-of-k bound is a proxy that E2 measures directly; the action and observation channels of the level effect are not separable without a dollar cap, which is left to P3.1; FRED's terms for DTB3 are unread.
16. **Placement of the rulebook.** The design asked that its shared definitions be copied as the registration's first section. This draft places them in §6, after the question, facts, claims and design they refer to, so that the document reads in the order of R1's and R5's registrations; their text is unchanged except for the substitutions above [INFERENCE: an editorial choice].
17. **E4's random portfolios.** The design names "random long-only portfolios of the 20 stocks" without a count or weight law. §5.5 fixes 10,000 flat-Dirichlet portfolios with generator seed 0 [INFERENCE: drafted here].
18. **E2 in `claims.json`.** The design reports E2's quantiles outside every family and gives no verdict rule for them. This draft gives E2 no `claims.json` entry [INFERENCE].
19. **R-eval's generator.** E1 seeds it at the start of each traded slice; E8 seeded it once before each model's replay. SD-10's replays use E1's rule in both experiments [INFERENCE: one rule for one replay].
20. **Two same-seed fits that differ.** E1 and E8 treat this as not void (§12); E1-10k's void table said "stop; determinism is a precondition of every comparison". E1-10k shares E1's code, so E1's rule is used.
21. **E3-0's stricter void rules.** E3-0 voids the bridge, and repeats it, if a metric is read early, and classifies every training-path change hunk by hunk; E1 and E8 label an early look post hoc. Both are kept, each for its own experiment (§12).
22. **E8's MDE formula.** The design's E8 MDEs use E8's two-quantile formula, not the exact noncentral t used for E1; §9 says so and prints the exact values beside. E1's per-agent 10-seed MDEs, which the cut-off fallback needs, were not in the specifications; §9's row was computed for this draft from E1's null sds by E1's own method.
23. **E1-L's gates.** E1-L's completeness gate C is added to §5.2, and L0 is recorded, not a gate, as E1-L specifies.
24. **C-91's level half.** E1's specification gave "strong risk-adjusted performance" to E1-10k; E8's reports it without a verdict, since "strong" has no threshold in v1. This draft follows E8's reading (§4).
25. **Partial optional items.** E1-L and the E1-S training arm keep their own partial rules (§5.6); the other optional items had none, and SD-12 reports them as started and not finished [INFERENCE].
26. **E8-P's rule.** The design registers E8-P with no metric, comparison or verdict rule. This draft says so and leaves them to E8-P's own registration before its freeze (§5.7) [INFERENCE].
27. **The studentised p and interval of SD-4(b), and the per-seed-mean interval of SD-5's ✅.** The design names the methods; this draft writes out the p-value, the percentile-t interval, the block rounding and R1's resampling parameters, read from `reports/r1-finrl-ensemble/evidence/l2.py` and `l1.py` at `e965b20` [INFERENCE].

## Appendix A. Derivations

**A.1 The prediction interval and the conjoint ✗.** For n exchangeable seed values and one further draw X from the same distribution, P(X lies above all n values) = 1/(n + 1). The registered ✗ needs v1's value above PI *and* above every seed, so under the hypothesis that v1's value is one more draw of the arm, its false-✗ rate is at most 1/21 at n = 20, for any distribution. PI alone has a false-✗ rate of 0.025 under normality and reached 0.055 under right skew in simulation. At n = 20, t₀.₉₇₅,₁₉ · √(1 + 1/20) = 2.093 × 1.0247 = 2.145. Adding the "beyond every seed" condition widens the 80%-probability gap from 2.461 to 2.538 seed sd.

**A.2 E1's MDEs and cell probabilities.** Null model: under "refitting changes nothing", F's 2020 model behaves like another independent fit. For R0 setup B, seed i's curve through 2019-12-31 is spliced onto seed j's 2020 growth; the 20 ordered pairs per agent give null draws of F − O, whose sds are the first row of §9's E1 table (pooled 8.75 pp; planning sd at the one-sided 80% upper bound with 20 df, 1.171 × 8.75 = 10.25 pp). MDEs are for a two-sided paired t at 20 seeds, 80% power, by the noncentral t: 0.660 sd at α 0.05 and 0.838 sd at α 0.01. Cell probabilities under Holm (prediction m) are by simulation at those sds.

**A.3 E8's planning model.** Per-year log growth of each seed's account has sd 5.92 / 6.93 / 6.81 / 10.75 / 7.13 pp (A2C / PPO / DDPG / TD3 / SAC), with within-seed correlation 0.73 between arms, from R0 B's committed curves; d_s's planning sd follows from the four retrained years and the 252/1,003 annualisation (§9's E8 table). MDEs are by E8's registered formula, (t₁₋α/₂,ₙ₋₁ + t₀.₈₀,ₙ₋₁) · sd/√n; the exact noncentral t is about 1% higher at 20 seeds and 2% at 10. At the planning sd and 20 seeds, A2C and DDPG are ✗ with probability 0.975–0.995 if the true effect is 0 and reach ✅ with 0.950 if c_L is true; PPO is ✗ with 0.959–0.972 at 0 and reaches ✅ with 0.846–0.935 at c_L; SAC is ? with 0.738–0.762 at 0 and 0.742–0.893 at c_L (200,000 draws, T left out, so ✅ is an upper bound). The floor on T's SE is 0.91 / 1.30 / 1.14 / 1.49 / 1.79 log points, and T's one-sided MDE floor 2.26 / 3.22 / 2.82 / 3.71 / 4.46.

**A.4 Best-of-k.** If v1's 55.51% were the best of k independent draws of one configuration, its expected position is m̄ + c_k · s. c_k at 20 seeds by conditional Monte Carlo with 2,000,000 draws: c₄ = 2.810, c₅ = 2.912; the same procedure reproduces the exact k = 1 value 2.145.

**A.5 Translation of v1's claims to E8's unit.** c_L = 100 · (252/253) · ln((1 + cum_F)/(1 + cum_O)) with v1's printed cumulative returns: A2C 45.23% → 68.73%, PPO 63.71% → 74.84%, SAC 93.32% → 97.51%, DDPG 142.26% → 68.72%, TD3 101.93% → 101.61%, giving +14.94, +6.55, +2.14, −36.03 and −0.16. On E8, 1,003 of 1,130 returns are traded by retrained policies (89%), against 50% in v1's design, which is why v1's annual-return sizes are not on E8's scale.

**A.6 T2's statistic.** For fixed pooled values, t_a² is a monotone function of |x̄ − ȳ|, so each term is the exact two-sided difference-in-means permutation test of its agent. Q's size under the simulated null was 0.029 at α 0.025 and 0.055 at α 0.05 (4,000 simulations); an exact permutation test cannot exceed its level under exchangeability, so these are Monte Carlo noise. With rung 0 := R0 B + 10 pp in every agent, the exact p is 0.028982.

## Appendix B. Placeholders

| Placeholder | What fills it | When |
| --- | --- | --- |
| NEW-ID | the report id the owner names | before the notice |
| [DATE-WRITTEN], [NOTICE-DATE], [MERGE-DATE] | the final draft date; 2026-12-07 (fallback 2026-12-14); 2026-12-21 (fallback 2026-12-28) | at the notice and the merge |
| [A0-REG] | the commit of A0's registration (the same name in A0's registration and the v2 draft) | 2026-12-21 |
| [C:CODE] | the code commit every run carries | the addendum of §13 |
| [HASH:F_U], [HASH:F_H], [HASH:F_H′], [HASH:F_21], [HASH:F_21S], [HASH:e1l], [HASH:f8_unadjusted], [HASH:F_8], [HASH:F_8L], [HASH:SPY], [HASH:GSPC], [HASH:DTB3], and for 0P [HASH:F_U-0P], [HASH:F_R0] | the sha256 of each file | at download; recorded in `data.json` and the addendum |
| [K21] | the 20 registered F_21 constants (T: 1.279109394), from the 2026-11-22 level-ratio file (sha256 `4220b619…13d1`), and the F_8L constants k_i | before the merge (K21), after G2 (k_i) |
| [SCIPY-VERSION] | the SciPy release pinned in the lock | the scorer's pull request |
| [P5:RATES] | TD3, SAC and DDPG CPU seconds per step on the 321-number env | the addendum |
| [E8-P:FREEZE-DATE] | E8-P's freeze date and first scored session, with its metric, comparison and verdict rule | E8-P's own registration, before the freeze |
| [REF:equivalence] | a verified bibliography entry for two one-sided tests | before the merge |
| [MDE-BOOT:E8] | the seed-bootstrap MDE of d_s at 20 seeds and α 0.01, recomputed in SD-7's unit from R0 B's committed curves on the planning model of A.3 | before the merge |
| [LINES] | repository line numbers re-checked on the merge commit | before the merge |

## Appendix C. Sources

Every number above is copied from the private notes, which are not in the repository, or from the repository at `e965b20`.

- Repository at `e965b20`: `reports/r0-wang-zhang-2026/` (`evidence/summary.json` for the setup-B interval, recomputed 2026-11-23: [5.258, 55.974], p 0.0263; `reply.md` for the notice address), `reports/r1-finrl-ensemble/` (`preregistration.md` §9 probe; `evidence/l2.py` `paired_difference` and `evidence/l1.py` `N_BOOT` for SD-4(a)'s per-seed-mean interval), `reports/r5-finrl-deepseek/`, `.plan/lab-protocol.md`, `.plan/paper-v2.md` (the fallback dates), `WHITEBOARD.md` rows 6, 8 and 13–23, `rl/` (`rl/bench/leaderboard.py` for the DSR variance floor of 1/n), `requirements.txt`.
- v1's LaTeX source (sha256 `30995e9c…`): lines 50–52 (authors and addresses), 63, 306–334, 336–345, 350, 352, 357.
- Citations: Lakens, D. (2024), "When and How to Deviate From a Preregistration", *Collabra: Psychology* 10(1), 117094, doi:10.1525/collabra.117094; Zhang, F., Li, Z., Peng, S. and Chen, Y. (2026), "When Alpha Disappears: A One-Switch Benchmark for Decision-Time Leakage in Financial Backtests", arXiv:2605.23959.
