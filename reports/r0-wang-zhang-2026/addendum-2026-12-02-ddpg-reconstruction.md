# DDPG sensitivity run on refreshed Yahoo data

This experiment measures seed variation under the trained-once DDPG
configuration behind Table 4. See the [local protocol](evidence/ddpg-2021-reconstruction/protocol.md) for the
settings recorded locally before training. This addendum leaves the R0 verdicts intact. It reruns the archived environment and learner
on a refreshed Yahoo panel with a compatible arm64 runtime. The archived
notebook's original Yahoo snapshot is unavailable in this checkout. Today's
price levels reflect later splits and revisions, which change features and
the buying power of its 100-share cap. At the first evaluation close
(2019-01-02), the combined value of 100 shares of each stock fell from
$335,359 in the 2021 records to $160,213 in the refreshed data. This
comparison uses the price anchors audited in [R7](../r7-wang-zhang-retest/report.md).

## Results

All five seeds completed 100,359 environment steps. The archived learner
finishes the rollout that crosses the requested 100,000 steps.

| Seed | Annualized return | Annualized Sharpe | Maximum drawdown |
| --- | ---: | ---: | ---: |
| 0 | 21.42% | 0.927 | −28.29% |
| 1 | 25.90% | 0.964 | −29.45% |
| 2 | 18.55% | 0.790 | −31.89% |
| 3 | 26.38% | 0.975 | −28.90% |
| 4 | 23.75% | 0.939 | −28.59% |
| Mean | 23.20% | 0.919 | −29.42% |
| Sample standard deviation | 3.26 pp | 0.075 | 1.44 pp |

Zero of five seeds reached the published 55.51% annualized return or 1.38
Sharpe. This describes the archived DDPG configuration on refreshed data
with the compatibility runtime. The differences in price levels and software
leave the seed distribution on the unavailable 2021 input unresolved. The
five seeds share the same market path.

All 15 seed-level metrics were independently recalculated from the daily equity
curves. The [summary](evidence/ddpg-2021-reconstruction/summary.json) has the full-precision results,
the [equity file](evidence/ddpg-2021-reconstruction/equity.json) has the evaluation paths, and the
[manifest](evidence/ddpg-2021-reconstruction/manifest.json) pins the archived code, runner, input and
runtime.

## Verify and reproduce

Run from the repository root with full Git history. The offline verifier
recalculates the published metrics from saved curves. The optional price
argument also verifies the frozen local input against the recorded hash.

```sh
experiment="$PWD/reports/r0-wang-zhang-2026/evidence/ddpg-2021-reconstruction"
python3 "$experiment/verify.py"
python3 "$experiment/verify.py" --prices /path/to/frozen-prices.csv
```

To rebuild the published evidence from saved run outputs, pass a new output
directory. The command checks the prepared feature hash, matches the saved
seed metrics to the summary, and verifies the repackaged curves.

```sh
python3 "$experiment/verify.py" --package-run /path/to/run --evidence /path/to/new-evidence
```

The original rerun used Python 3.10.19 on macOS 26.5.2 (Apple Silicon) with the
[runtime freeze](evidence/ddpg-2021-reconstruction/runtime.txt). A full
rerun with the frozen price file is:

```sh
(
set -eu
work="$(mktemp -d)"
mkdir "$work/archive"
git archive 848a6114a10cc603167e780646dc793eaffd3bbe rl | tar -x -C "$work/archive"
python3.10 -m venv "$work/venv"
python="$work/venv/bin/python"
# Gym 0.18.0 requires an older wheel builder.
"$python" -m pip install pip==24.0 setuptools==65.7.0 wheel==0.38.4
"$python" -m pip install --no-deps --no-build-isolation -r "$experiment/runtime.txt"
export MPLCONFIGDIR="$work/mpl"
"$python" "$experiment/reproduce.py" "$work/archive" "$work/run" prepare /path/to/frozen-prices.csv
for seed in 0 1 2 3 4; do
  "$python" "$experiment/reproduce.py" "$work/archive" "$work/run" train "$seed"
done
"$python" "$experiment/reproduce.py" "$work/archive" "$work/run" summarize
python3 "$experiment/verify.py" --package-run "$work/run" --evidence "$work/verified"
)
```

The wrapper verifies the archived source and installed runtime before the
historical runner starts. The raw price file and processed features remain
local. The [download script](evidence/ddpg-2021-reconstruction/download.py)
can reconstruct the vendor table today, subject to later revisions in
Yahoo's history. The downloaded file must match the recorded hash to rerun
this exact experiment.
