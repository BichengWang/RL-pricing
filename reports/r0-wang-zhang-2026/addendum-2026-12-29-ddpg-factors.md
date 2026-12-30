# Fill, fee or hyperparameters: none explains the archived DDPG result

A 2 × 2 × 2 study of the archived DDPG setup with five seeds per cell, plus 15 more seeds
of the archived cell: 55 runs on one new price download. The
[protocol](evidence/ddpg-factors/protocol.md) merged in #197 before any run. R0's verdicts
don't change.

## Results

**The claim.** No run reaches 55.51% a year; the best is 36.2%. One run of 55 reaches a
Sharpe ratio of 1.38 (Stable-Baselines3 defaults, fee charged, close fill: 1.381).

**One new run of the archived setup.** From 20 seeds, the 95% prediction interval is 13.9%
to 36.8% for the annual return and 0.63 to 1.31 for the Sharpe ratio. The reported 55.51%
and 1.38 both lie outside.

**Main effects.** Each is the mean change when a factor leaves its archived level, averaged
over the other two factors.

| Factor | Change | Annual return (points) | Sample SD over seeds | Seeds up / down | Sharpe |
| --- | --- | ---: | ---: | ---: | ---: |
| Fee per side | 0.1% to 0 | +2.4 | 2.3 | 4 / 1 | +0.06 |
| Fill | signal close to next open | −2.3 | 2.4 | 2 / 3 | −0.06 |
| Hyperparameters | archived to library defaults | +2.0 | 5.5 | 3 / 2 | +0.06 |

The fee has the largest effect on the return, but no factor moves the return the same way
on all five seeds, so the protocol names no direction. (Removing the fee raises the Sharpe
ratio on all five, by 0.0004 to 0.18.) All three effects are smaller than the shift
that a new price download causes: the archived cell's five-seed mean was 23.2% on
December 2, 29.2% on December 29 and 26.7% here. The factors cannot be told apart from
that.

**Cells.** Mean annual return over seeds 0 to 4, with the range.

| Fill | Fee | Archived hyperparameters | Library defaults |
| --- | --- | ---: | ---: |
| Close | 0.1% | 26.7% (17.4 to 34.4) | 28.4% (23.8 to 36.2) |
| Close | 0 | 25.3% (14.9 to 29.2) | 28.1% (22.2 to 33.8) |
| Next open | 0.1% | 18.9% (9.2 to 26.6) | 25.1% (16.8 to 34.2) |
| Next open | 0 | 29.0% (26.5 to 32.3) | 26.2% (18.5 to 32.3) |

**The fill study did not repeat in full.** The [fill-timing rerun](addendum-2026-12-29-ddpg-fill-timing.md)
found the next-open fill lower on all five seeds, by 6.1 points on average. The same two
cells here differ by 7.8 points on average, but one seed goes the other way, and averaged
over all four settings of fee and hyperparameters the effect is 2.3 points. Read the fill's cost as uncertain in size
and not consistent across seeds.

All runs share one price path, so nothing here is a significance test.

## Deviations

- The first dispatch (workflow run 52649998187) is void. A workflow mistake trained every
  run for one episode instead of 100,000 steps. The step counts showed it and no result was
  read (#198). The results here come from run 52653014650, in which all 55 runs completed
  100,359 steps.
- `run.py summarize` could not write its output, because one value was a NumPy type. It was
  changed after the runs to convert that value to a float. The calculation is the same.

## Check and rerun

`evidence/ddpg-factors/results.json` holds the manifest, every run's metrics, the analysis
and the daily equity curves. `gh workflow run ddpg-factors.yml` repeats the study on a new
price download in about three hours. The prices are not published; their hash is in the
manifest.
