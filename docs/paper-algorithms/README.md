# Is the Algorithm the Bottleneck?

Working draft of the paper from plan P2.9
([`new-rl-algorithms.md`](../../.plan/new-rl-algorithms.md)). It asks how much of
a portfolio agent's result is due to its RL algorithm, with the gradient computed
through the backtest as the reference. It is separate from arXiv v2, whose source
is in [`docs/paper/`](../paper/README.md).

**Status, 2026-12-23.** Written: question, related work, theory with proofs,
planning runs, design. Empty: the results. No registered run has started, and
none may start before the registration merges.

## Build

```sh
cd docs/paper-algorithms
python make_numbers.py   # numbers.tex from pilots.json
tectonic main.tex
```

`main.pdf` is generated locally and is not committed.

## Numbers

Every table row, plot and quoted value comes from `pilots.json` through
`make_numbers.py`; none is typed into `main.tex`, except the figures quoted from
other papers, the settings of the runs and the design. `python make_numbers.py
--check` fails when `numbers.tex` is stale. `pilots.json` summarises the
planning runs and holds the SHA-256 of the planning scripts and outputs behind
it; the runs used the repository at `efabee1`. The registration commits those
files.

## Venues

Read on the venues' own pages on 2026-12-23. The proposed schedule has results on
2027-02-12, if whiteboard rows 26 to 29 are settled and the registration has
merged by mid-January.

| Venue | Dates | Fit |
| --- | --- | --- |
| [Reinforcement Learning Journal](https://rlj.org/submit) | Rolling, reopens 2027-01-01. A paper accepted by 2027-05-01 can be [presented at RLC 2027](https://rl-conference.cc/2027/index.html); the target for a decision is eight weeks, so submit by 2027-03-01 | Reviews whether claims match evidence; evaluation and replicability are in scope. Anonymous, 8 pages recommended and 12 at most, with a cover page of contributions |
| [TMLR](https://jmlr.org/tmlr/acceptance-criteria.html) | Rolling, reopens 2027-01-04 | The same criterion; novelty is not required. Fallback |
| [UAI 2027](https://www.auai.org/uai2027/important_dates) | 2027-02-26 | Two weeks after the results |
| ICAIF 2027, NeurIPS 2027 | No call yet | Check again in March |

[ICML 2027](https://icml.cc/Conferences/2027/Dates) (01-22) and
[KDD 2027](https://kdd2027.kdd.org/research-track-call-for-papers/) (01-25) close
before there are results.

## Left to the owner

- Report slot, author list, data and compute, and venue
  ([`WHITEBOARD.md`](../../WHITEBOARD.md) rows 26 to 29).
- An author's reading of the whole text. RLJ and TMLR hold the authors
  responsible for every claim.
- The disclosures the venue asks for, and an anonymous copy for review.
