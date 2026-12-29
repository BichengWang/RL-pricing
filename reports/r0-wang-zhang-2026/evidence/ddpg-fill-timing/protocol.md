# What filling at the next open changes for the archived DDPG setup

Protocol for a paired rerun, merged before any of its runs. It changes no R0 or R7
verdict.

## Question

The [December reconstruction](../ddpg-2021-reconstruction/protocol.md) fills orders at
the close that produced the signal, as the 2021 code does. R0's setups fill at the next
open but differ from that code in other settings too. How much of the result depends on
the fill alone?

## Design

- Two arms, seeds 0 to 4, ten runs. Everything except the fill is the December runner's:
  archived environment, learner, schedule, 14 indicators, 100-share cap, 0.1% fee per
  side, 100,000 requested timesteps and evaluation routine. `run.py` imports that runner
  unchanged.
  - **close**: orders fill at the close of the decision session, as archived.
  - **open**: the same decision on the same observation fills at the next session's
    open. Buying power is computed at the fill price. The account is marked at closes.
- Each arm trains and evaluates with its own fill.
- One new Yahoo download serves both arms, because the December price file is not
  redistributable. December's file and this one can differ through later revisions.
- The archived table pairs dividend-adjusted closes with unadjusted opens. A fill at that
  open would mix two price scales, so the open arm fills at `open × adjusted close /
  close` of the fill session. The observation is the archived one in both arms.

## Measures

For each seed: annualized return, Sharpe ratio and maximum drawdown with the December
definitions, and the open arm minus the close arm. Then the mean, sample standard
deviation and range of the five differences, and how many runs in each arm reach the
reported 55.51% or 1.38.

## Reading

Descriptive only. Five seeds share one price path, so no test and no interval for other
periods. We name a direction only if all five differences share a sign, and otherwise
report no consistent direction. The same seed gives both arms the same initial networks,
but the trajectories diverge after the first fill, so pairing removes little noise.

December's close-fill mean was 23.2% and no seed reached 55.51%. The fill can therefore
not explain that shortfall unless the open arm is higher. What this measures is how far
R0's next-open results are comparable with the archived setup.

## Limits

One agent, one window, refreshed prices, a compatibility runtime. The close arm is not an
independent replication of December's. A run that fails is repeated once with the same
seed and reported.
