# R7 — What the 2021 records support

R7 re-reads [Wang & Zhang v1](https://arxiv.org/abs/2609.31870v1) and the
committed R0 records. This analysis is post hoc: the 2019–2020 window and R0
runs were already examined. The [specification](preregistration.md) and
[pre-run addendum](addendum-2026-12-01.md) preceded the analysis code. R7
trained no policy, ran no backtest, and changes no R0 verdict.

## The historical record

- All 63 cells of v1 Table 3 match the saved LSTM metrics. In Table 4, 70 of
  72 match the most precise saved copy at v1's printed precision. TD3's
  trained-once drawdown rounds to −25.23% from the evaluation stream and
  −25.24% from the tear sheet, so allowing either copy gives 71 of 72.
- The remaining discrepancy is an erratum: all seven distinct notebook blobs
  with the reported retrained DDPG run give −27.696% maximum drawdown, not
  v1's −33.52%. At the published precision the correction is −27.70%.
- The 55.51% trained-once DDPG return is a saved result, not independent
  evidence of performance: it followed a replay-buffer change, after earlier
  configurations had already been scored on the same test window. This
  history, not the R0 re-examination, is why the revision withdraws the claim.
- The 2021 price anchors support endpoint returns for 1/N and the 100-share
  basket, but not Sharpe or drawdown. The LSTM rows trade SPY without fees or
  financing costs; they do not provide a like-for-like comparison with DRL.

## What the R0 curves add

The five-policy ensemble's smallest one-sided bootstrap p was 0.1182 (SAC,
setup B), and Holm rejected 0 of 15 comparisons to 1/N. The seed-1 stability
run gave 0.1190 for the same comparison; no cell changed its decision at
0.05. StepM and SPA were not triggered. SAC B's ensemble Sharpe difference
was +0.220; the mean of individual-seed differences was +0.125 (95% paired
interval [−0.342, +0.453]).

In B, the estimated 80%-power minimum detectable annualised Sharpe difference
was 0.329–0.471 before multiplicity adjustment and 0.470–0.673 at Holm's
first threshold. A non-rejection here is not evidence of equivalence or of
no skill. The two-year path and the hindsight-selected stock list do not
establish generalisation. Forward retraining was not re-tested.

Under the registered DSR formula, DDPG's break-even trial count is 2 with the
variance floor, versus 6, 80 and 3 under the three unfloored inputs. The
planning calculation for the four-session input gave 85 because it omitted
the normal-moments denominator term. This is a difference from the planning
value, not a change of the registered equation.

## Audit trail

- [Run manifest](evidence/a0/manifest.json), [reproduction commands](evidence/a0/README.md)
  and [checksums](evidence/a0/SHA256SUMS).
- [Notebook trace](evidence/a0/history.json), [primary test](evidence/a0/primary.json),
  [tables and JSON keys](evidence/a0/tables.md), [full analysis](evidence/a0/summary.json)
  and [claim readings](evidence/a0/readings.json).

Both fresh checkouts at code commit `366ba734a122ec681f373fa9e9808ac7fffd4abf`
produced identical checksummed artifacts. R0's critical fields matched; the
maximum absolute error against its rounded per-run metrics was `4.99365805e-05`.
