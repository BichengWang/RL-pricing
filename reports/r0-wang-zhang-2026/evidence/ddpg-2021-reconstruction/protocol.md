# Trained-once DDPG notebook replication

Protocol recorded on 2026-12-02 before training or evaluating any historical
seed in this experiment. Previous results on this window are already public.
This experiment estimates variability across new training seeds on the same
market path. It leaves R0's verdicts and R7's historical findings intact.

## Design

- Use the archived notebook and Python modules from
  `848a6114a10cc603167e780646dc793eaffd3bbe`. Follow notebook cells 8–27,
  36–37, 46, 48 and 51 for the DDPG arm. Omit the other agents, training-set
  performance plots, and SPY tear sheet. Preserve the archived environment's
  reset and fee handling and use its own prediction routine.
- Use its original 20 symbols, dates and 14 technical indicators. Training
  covers 2000–2018 and evaluation covers 2019–2020. Verify the notebook's
  4,779 training sessions and 505 evaluation sessions, the ticker list, and
  the absence of duplicate ticker-session observations. Use one hashed daily
  price file for all seeds.
- Prefer the 2021 Yahoo Finance snapshot. If it is unavailable, use today's
  Yahoo Finance download with the archived downloader's column conventions
  (adjusted close and the vendor's open, high and low). Label those results as
  a reconstruction on refreshed data. Later splits and dividend revisions can
  change price-dependent features and the dollar value of the share cap.
  Stop if Yahoo history is unavailable or validation fails. Raw vendor prices
  stay in the local working directory.
- Use the original share environment with fills at the signal close, a 100-share
  action cap, 0.1% fees per side, $1 million initial capital, reward scaling
  of 1e-6, and no turbulence threshold. Use DDPG with the default MLP and
  archived Stable-Baselines3 0.11.0a4 update schedule, no explicit action
  noise, batch size 128, replay buffer 10,000, learning rate 0.0005, and a
  requested 100,000 timesteps. Record actual timesteps since the archived
  collector can finish an episode past the requested limit.
- Train and evaluate five independent seeds numbered 0–4 on CPU. Record
  versions and any substitutions for the historical lock. A modern PyTorch
  runtime on arm64 is a compatibility substitution. A synthetic smoke run may
  check the training path before price data are available and cannot enter the
  results.

## Outputs and interpretation

Report the annualized return (primary), Sharpe ratio and maximum drawdown
from the daily account values using the 2021 Empyrical conventions. Report
every seed, mean, sample standard deviation, range, and number of runs that
reach the reported 55.51% annual return or 1.38 Sharpe. Keep the results
descriptive given five seeds and one market path. Save daily equity curves and
a manifest with the data and runner hashes and package versions. If the
original vendor snapshot is absent, the observed spread applies to the
reconstruction. The 2021 run-selection history, out-of-sample generalization,
and the isolated effect of fill timing are separate questions.
