# R7 A0: analysis of committed records

A0 is post hoc. It implements the [registration](../../preregistration.md)
and [pre-run addendum](../../addendum-2026-12-01.md). It downloads no data,
trains no policy, and runs no backtest. It does not change R0's verdicts.

## Reproduce

Use a full clone checked out at the code commit recorded in `manifest.json`
(after the code PR merges), with Python 3.13 and the repository lock:

```sh
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install -e . --no-deps
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
A0=reports/r7-wang-zhang-retest/evidence/a0
export PYTHONPATH=$PWD
.venv/bin/python "$A0/run_a0.py" --check-inputs
.venv/bin/python "$A0/run_a0.py" --out /tmp/r7-a0 --boot 20000 --seeds 0 1
.venv/bin/python "$A0/figures_a0.py" --out /tmp/r7-a0/figures
A0_FULL=1 .venv/bin/python -m pytest -q tests/test_a0_{stats,market,records,reproduce}.py
```

Repeat in a fresh full checkout at the same code commit on the same machine.
Compare every file under the output directory, including `figures/`, by
SHA-256; only `run.log` and `run_times.json` are exempt. The locked CI job
checks the committed summary independently once the output PR exists.

`primary.json` is the family F-1N output written before secondary analyses.
`summary.json` has the complete statistics under A0.1–A0.9. `tables.md`
points to exact keys; `readings.json` records claim readings, not verdicts.
`history.json` traces notebook values and price anchors by git object and cell.
The 2021 baskets lack daily prices; their Sharpe and drawdown are unavailable.
Only the D11 AMZN, NVDA and basket cap information is emitted.

For the v1 provenance check only, supply the versioned arXiv source archive to
`check_v1_cells.py --eprint PATH`. Both bytestring hashes must match before
any transcribed cell is checked. The archive itself is not part of the repo.
