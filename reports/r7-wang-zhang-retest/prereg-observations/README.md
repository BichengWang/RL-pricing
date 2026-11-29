# Observations made before the R7 registration

These files were computed from committed records before
[`../preregistration.md`](../preregistration.md) merged, and are committed
with it. They are observations, not A0 code: the registration lists every
value they produced as known (its §3.1, items K1 to K27) or as a planning
value (its §9), and its §5.4 gives the sha256 of each file. The A0 code does
not read them. Nothing in them trained an agent or ran a backtest.

| File | First computed | What it is |
| --- | --- | --- |
| `a0_planning.py`, `a0_planning.out` | 2026-11-22 | precision and power planning values from R0's per-seed records; prototype timings on synthetic returns |
| `session_sharpes.py`, `session_sharpes.out` | 2026-11-22 | the once-trained tear-sheet lines stored in the 2021 notebooks |
| `spec_checks.py`, `spec_checks.out` | 2026-11-22 | checks of the A0 specification on R0's `summary.json` and on v1's printed Table 4 |
| `dsr_floor.py`, `dsr_floor.out` | 2026-11-22 | deflated-Sharpe grids under the variance inputs Var-1 to Var-4 (registration §7.4), floored and unfloored |
| `run_inventory.tsv` | 2026-11-21 | the 2021 run inventory (below) |
| `registration_checks.py`, `registration_checks.out` | 2026-11-23 | the checks made on the registration (its §1) |

## Changes made on 2026-11-29, before the registration merged

- Comments, printed labels and the inventory's provenance column were edited
  to remove working labels and references to the private notes, which are not
  in the repository. The rolling sessions are named RS1 to RS9 and the
  variance inputs Var-1 to Var-4, as in the registration. No computation
  changed.
- `spec_checks.py` gained its last five blocks: the Friedman test on per-seed
  Sharpe ranks, the C-61 arithmetic, the power of the PI rule at DDPG's excess
  in setup B, the drawdown half-widths in setup B and the MDE at Holm's first
  bar. Their values were first computed on 2026-11-22 by separate commands,
  whose lines were added to the end of the output; the script now computes
  them, so that every line of `spec_checks.out` comes from it.
- Every output was regenerated from the repository root with the commands
  below, on Python 3.13 with numpy 2.5.3 and SciPy 1.18.1. Apart from the
  edited labels, the new block headings and the wall times of
  `a0_planning.out` (blocks "P6 timing" and "P6b prototype timing"), every
  line equals the first computation.

## Reproduce

From the root of a full clone (never `--depth`), at any commit that holds the
R0 records:

```text
O=reports/r7-wang-zhang-retest/prereg-observations
PYTHONPATH=$PWD python $O/a0_planning.py . $O/run_inventory.tsv > $O/a0_planning.out
python $O/session_sharpes.py . > $O/session_sharpes.out
python $O/spec_checks.py . > $O/spec_checks.out
python $O/dsr_floor.py > $O/dsr_floor.out
PYTHONPATH=$PWD python $O/registration_checks.py . > $O/registration_checks.out
```

- `spec_checks.py` uses SciPy, which `requirements.txt` does not pin. Its
  output can differ in the last digit under another SciPy version.
- The wall times of `a0_planning.out` do not reproduce. Every other line of
  every output is deterministic.

## The run inventory

`run_inventory.tsv` is a derivative, not a record. It was made by hand from
the stored outputs of the 2021 notebooks, one row per session, and
`a0_planning.py` block P5 reads it to count trials. Rows S1 to S6 are the
once-trained sessions, RS1 to RS9 the rolling sessions and L1 the LSTM
backtests; "(REPORTED)" marks the sessions behind v1's tables. The blobs it
summarises are listed with their ids in the registration's §5.2. The A0 code
rebuilds the same history from those blobs and reports any difference.

## Block names

The registration cites the outputs by block. Blocks P1 to P6b of
`a0_planning.out` and C1 to C9 of `registration_checks.out` are named by their
labels, and the blocks of `spec_checks.out` by their headings. The labels P1
to P6b and C1 to C9 are the scripts' own and are unrelated to v1's claim ids
(C-05 and the like).
