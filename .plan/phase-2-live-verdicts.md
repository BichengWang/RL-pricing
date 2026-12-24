# Phase 2: live verdicts (2027-01-01 → 2027-03-31)

Goal: the first prospective verdict on a famous LLM trading agent, a fourth
report, and a site that makes the reports easy to share.

| ID | Task | Owner | Depends on | Acceptance |
| --- | --- | --- | --- | --- |
| P2.1 | Publish R2 (TradingAgents replication and contamination) | agent | P1.2 | Published **2027-01-05** with reply |
| P2.2 | **R3 TradingAgents live verdict**: window from the fill after the first verified ledger entry (target 2026-10-23, deadline 2026-10-30) to 2027-01-29, 62 to 67 sessions, scored against buy-and-hold of each ticker. The paper's rule baselines state no parameters, so R3 does not run them (R3 pre-registration §4) | agent | P0.5 | Draft to authors **2027-02-08**; published **2027-02-15**; the report states the smallest detectable effect for its session count |
| P2.3 | R4 (AlphaMix+ or RD-Agent(Q), per P1.7) | agent | P1.7 | Draft 2027-03-08; published **2027-03-15** |
| P2.4 | Probability of backtest overfitting (combinatorially purged cross-validation) in `rl/bench/scoring.py`, used in R4 | agent | – | Matches a published worked example; reported where configurations were selected |
| P2.5 | GitHub Pages site: verdict table, one page per report, leaderboard, live charts; built by CI from the repository | agent | P0.2 | Site deploys on every merge; every report has a shareable URL and a social card |
| P2.6 | arXiv v2 of Wang & Zhang 2609.31870 with the R0 findings; plan in [paper-v2.md](paper-v2.md). Its analysis-only re-reading of committed records (A0) is report R7, `r7-wang-zhang-retest` | owner | P0.3 | v2 posted |
| P2.7 | ai-hedge-fund as a live ledger entrant (not a report); only if the API budget allows | agent | P0.4 | Ledger entries daily; appears in the live table |
| P2.8 | Monthly live reports for December, January and February | CI | P0.8 | Committed on 2 January, 2 February and 2 March |
| P2.9 | **On hold**: new RL algorithms (GRPO, GSPO) and the computed gradient against v2's PPO; plan in [new-rl-algorithms.md](new-rl-algorithms.md) | agent | Data and compute ([#186](https://github.com/BichengWang/RL-pricing/issues/186), Yue Wu), then the final registration ([draft](../reports/r8-policy-gradient-reference/preregistration.md)) | Registration final before the study's code and runs, with the planning scripts and outputs disclosed; Q1 to Q4 answered under the registered rules and published as report R8 on 2027-04-15 |

## Exit criteria

- R2, R3, R4 published on schedule.
- Site live.
- At least two outside citations or write-ups of a report.
