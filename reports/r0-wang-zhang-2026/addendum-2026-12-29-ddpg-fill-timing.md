# What filling at the next open costs the archived DDPG setup

A paired rerun of the [December 2 reconstruction](addendum-2026-12-02-ddpg-reconstruction.md)
with one change: orders fill at the next session's open instead of the close that
produced the signal. The [protocol](evidence/ddpg-fill-timing/protocol.md) merged in
#193 before any run. R0's verdicts don't change.

**Later the same day:** a [55-run study](addendum-2026-12-29-ddpg-factors.md) on another
download found the same direction on four of five seeds in this setup, and a smaller effect
(2.3 points) averaged over two fees and two sets of hyperparameters. The consistent sign below did not repeat.

## Results

All ten runs completed 100,359 steps. Differences are next open minus signal close.

| Seed | Return, close | Return, open | Difference (points) | Sharpe, close | Sharpe, open | Difference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 33.69% | 19.02% | −14.67 | 1.224 | 0.842 | −0.38 |
| 1 | 24.38% | 21.93% | −2.45 | 0.923 | 0.855 | −0.07 |
| 2 | 28.72% | 20.43% | −8.29 | 1.082 | 0.849 | −0.23 |
| 3 | 28.53% | 23.88% | −4.65 | 1.087 | 0.914 | −0.17 |
| 4 | 30.74% | 30.14% | −0.60 | 1.113 | 1.079 | −0.03 |
| Mean | 29.21% | 23.08% | −6.13 | 1.086 | 0.908 | −0.18 |
| Sample SD | 3.41 | 4.34 | 5.57 | 0.108 | 0.100 | 0.14 |

- **Direction.** The next-open fill lowers the return and the Sharpe ratio on all five
  seeds, which is what the protocol requires before naming a direction.
- **The claim.** No run in either arm reaches 55.51% or a Sharpe ratio of 1.38. The fill
  does not explain the gap: the close arm, which favors the claim, averages 29.2%.
- **Size.** Treat it as uncertain. The close arm repeats the December 2 setup and seeds
  on a new download of the same prices, and its mean moved from 23.2% to 29.2%.
  That is as large as the fill effect. The operating system and the Python patch version
  also changed.

Five seeds share one price path, so nothing here is a significance test.

## Check and rerun

`evidence/ddpg-fill-timing/results.json` holds the manifest, every seed's metrics, the
differences and the daily equity curves. To rerun, build the archived code and runtime as
in the December 2 addendum (gym 0.18.0 may need `opencv-python>=3.` corrected to `>=3` in
its `setup.py`), then, with the archive on `PYTHONPATH`:

```sh
run=reports/r0-wang-zhang-2026/evidence/ddpg-fill-timing/run.py
python $run WORK download && python $run WORK prepare
python $run WORK train close 0    # and seeds 1-4, and `open`
python $run WORK summarize results.json
```

One run takes 8 to 13 minutes on one core. The prices stay local; their hashes are in the
manifest.
