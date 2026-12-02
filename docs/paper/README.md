# Deep Reinforcement Learning for Equity Trading

This manuscript is the proposed revision of [arXiv:2609.31870v1](https://arxiv.org/abs/2609.31870v1).
It traces the 2021 tables, corrects the retrained DDPG drawdown, and withdraws
the 55.51% headline as independent performance evidence. The R0 re-analysis
is post hoc and does not test forward retraining.

## Build

```sh
cd docs/paper
tectonic main.tex
```

`main.tex` and `references.bib` are the build inputs; `main.pdf` is generated
locally and is not committed. Tectonic builds the manuscript; arXiv's
compiler has not been tested.

## Audit the numbers

- [Changes and claim ledger](CHANGES.md)
- [R7 findings and evidence](../../reports/r7-wang-zhang-retest/report.md)
- [Registered specification](../../reports/r7-wang-zhang-retest/preregistration.md)
  and [pre-run addendum](../../reports/r7-wang-zhang-retest/addendum-2026-12-01.md)
- [Run manifest](../../reports/r7-wang-zhang-retest/evidence/a0/manifest.json),
  [checksums](../../reports/r7-wang-zhang-retest/evidence/a0/SHA256SUMS)
  and [reproduction commands](../../reports/r7-wang-zhang-retest/evidence/a0/README.md)

Code merged as `366ba73`; the evidence merged as `f807a29`. Two independent
checkouts at the code commit matched all ten deterministic artifacts. No new
training runs, backtests or market-data downloads were needed.

## Submission gate

The manuscript has not been submitted to arXiv. Before uploading, obtain
arXiv's written guidance on replacing the jointly authored v1 with the
proposed sole-author revision, confirm the categories and licence (row 23 in
[`WHITEBOARD.md`](../../WHITEBOARD.md)), and inspect arXiv's compiled preview.
Both original authors are credited; the revision makes no institutional
affiliation claim.
