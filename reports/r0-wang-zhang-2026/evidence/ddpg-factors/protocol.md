# Fill, fee or hyperparameters: what moves the archived DDPG result

Protocol for 55 runs, merged before any of them. It extends the
[fill-timing protocol](../ddpg-fill-timing/protocol.md) and changes no R0 or R7 verdict.

**Note, 2026-12-29, before any full-length run.** The first dispatch (workflow run
52649998187) is void: a mistake in the workflow left the smoke flag on, so all 55 runs
trained one episode (4,779 steps) instead of 100,000 steps. The step counts showed it, and
no return, Sharpe ratio or drawdown from that attempt was read. The design below is
unchanged. The workflow now fails if a run stops short of 100,000 steps.

## Question

R0's setups differ from the archived DDPG code in the fill, the fee base and the
hyperparameters at once, and no run of ours reaches the reported 55.51%. Which of the
three moves the result most, and how wide is the range for one new run of the archived
setup?

## Design

A full 2 x 2 x 2 factorial with seeds 0 to 4 (40 runs), plus seeds 5 to 19 in the
archived cell (15 runs).

| Factor | Archived level | Other level |
| --- | --- | --- |
| Fill | `close`: the close that produced the signal | `open`: the next session's adjusted open |
| Fee per side | `fee`: 0.1% | `free`: 0 |
| Hyperparameters | `tuned`: batch 128, buffer 10,000, learning rate 0.0005 | `default`: Stable-Baselines3 0.11.0a4's batch 100, buffer 1,000,000, learning rate 0.001 |

- The archived cell is `close-fee-tuned`. Everything else is the December runner's, which
  `run.py` imports unchanged, and the fill is the fill-timing runner's.
- Each cell trains and evaluates with its own fill and fee.
- One new Yahoo download serves all 55 runs. The two cells of the fill-timing study are
  run again on it, because prices, processor and results differ between downloads and
  machines. No earlier run enters the analysis.
- The runs use GitHub-hosted Linux runners (`.github/workflows/ddpg-factors.yml`), four
  processes to a machine with one thread each, and the December package versions with the
  CPU build of PyTorch 1.13.1. Prices pass between jobs through the Actions cache and are
  never uploaded as an artifact.

## Measures

Annualized return (primary), Sharpe ratio and maximum drawdown, with the December
definitions.

1. **Main effects.** For each factor and seed: the mean of the four cells at the other
   level minus the mean of the four at the archived level. Then the mean, sample standard
   deviation and signs over the five seeds.
2. **Cells.** The mean and range of each of the eight cells, so that an interaction can be
   seen. No interaction is tested.
3. **One new run.** In the archived cell, mean ± t(19) · s · √(1 + 1/20), the 95%
   prediction interval for the return of one new training run, and the same for the
   Sharpe ratio.
4. **The claim.** The number of runs that reach 55.51% or a Sharpe ratio of 1.38, by cell.
5. **Drift.** The archived cell's mean over seeds 0 to 4 beside December 2's 23.20% and
   December 29's 29.21%.

## Reading

- The factor that moves the return most is the one with the largest absolute main effect.
  We name its direction only if all five seeds share its sign.
- If that effect is smaller than the largest gap between the three means in measure 5, we
  say that the factors cannot be told apart from a new download of the prices.
- We report whether 55.51% lies inside the 20-seed interval, either way.
- Descriptive only: all runs share one price path, so nothing here is a significance test
  or speaks for another period.

## Limits and failures

One agent, one window, refreshed prices, a compatibility runtime. Two levels per factor
say nothing about values between or beyond them. A run that fails is repeated once with
the same seed and reported. If the download or its validation fails, nothing runs.

The `smoke` mode trains one episode per cell to test the code. Its results are neither
printed nor kept.
