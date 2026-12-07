# P2.6: arXiv v2 of the paper

Status: decided 2026-11-29 ([`decisions.md`](decisions.md)). P2.6 is arXiv v2
only, on existing evidence, with no new runs. Its analysis-only re-reading of
committed records (A0) is report R7, `r7-wang-zhang-retest`. The plan was
proposed on 2026-11-22, and its drafts are public under
[`docs/paper/`](../docs/paper/README.md) from 2026-11-29
([`decisions.md`](decisions.md), 2026-11-23). Of the v2 decisions on the
whiteboard, only row 23 (arXiv metadata) is open; the owner settled
rows 17, 18 and 24 on 2026-12-01.
Owner: Bicheng Wang.

## What P2.6 is, and what it is not

The plan's line, in [`phase-2-live-verdicts.md`](phase-2-live-verdicts.md):
"arXiv v2 of Wang & Zhang 2609.31870 with the R0 findings", owned by the owner,
depending on P0.3 (the R0 report), with acceptance "v2 posted". P2.6 replaces
the lab's own paper on arXiv under the same identifier. It is a Phase 2 item
(2027-01-01 → 2027-03-31), but its work (R7's registration, A0's code, run and
outputs, and the paper's placeholders) falls mostly in December 2026, inside
Phase 1, and [`phase-1-first-reports.md`](phase-1-first-reports.md) does not
list it yet. v2 can post before Phase 2 opens, once both gates pass.
The lab paper P3.1 ([`phase-3-authority.md`](phase-3-authority.md)) is a new
paper, "Do trading-AI results survive? Pre-registered reproductions of N
published claims", across R0–R4 and the protocol. v2 is about one paper's
claims; P3.1's abstract would not lead with v1.

| Topic | In v2 | In P3.1 |
| --- | --- | --- |
| v1's claims and A0's readings of them | owns them; A0's readings are the lab's record under R7 | cites v2 and R7 in one row and one paragraph; reprints none of their tables or figures |
| R0 | restated as post hoc evidence about v1 | one of N re-tests |
| Protocol, verdict machinery, live track, ledger | used as instruments, in one paragraph | owns them |
| The turbulence rule: R0's setup A against B, and any ablation of it | one sentence | owns it |
| Survivorship-free ETF and crypto tasks, offline RL on crypto, benchmark-wide multiple-comparison and overfitting statistics | at most one paragraph of supporting evidence | owns them |
| Share environment against weights environment (R0's open question) | named as open | owns it |
| A point-in-time universe on licensed data | named as open | if data are bought |
| Forward retraining and the other claims R0 did not test | marked untested | not planned; a test needs its own registration and plan item |

One home per result set: if either paper goes to an archival venue, the other
does not reuse its results. Proposed: v2 stays on arXiv only, and the owner
settles the venue question before P3.1's drafting opens with Phase 3 on
2027-04-01.

## What exists today

As of 2026-11-29:

- **The research round** of 2026-11-21 and 2026-11-22 made a claim-by-claim
  inventory of v1 (95 claims), recovered the 2021 setup from git history,
  recomputed R0's and the README's numbers from committed records, and built a
  bibliography of 223 entries, each checked against a primary record. Nothing
  was trained or backtested. Private notes remain outside the repository;
  the paper cites independently checkable public evidence.
- **The drafts** (#159), public under [`docs/paper/`](../docs/paper/README.md)
  from 2026-11-29: the v2 text, [`main.tex`](../docs/paper/main.tex), with its
  bibliography and its claim-by-claim change list,
  [`CHANGES.md`](../docs/paper/CHANGES.md). A0's registration draft, which
  #159 published with them, is R7's registration,
  [`preregistration.md`](../reports/r7-wang-zhang-retest/preregistration.md),
  registered on 2026-11-29 in its own pull request (gate 1). The stage-2
  registration drafts and the draft `decisions.md` entry, which #159 also
  published, are removed (Not pursued).
- **The corrections of #159.** Of the 26 corrections to the R0 report and the
  README that the research round listed, 23 merged on 2026-11-29: the R0 ones
  under R0's dated Corrections section, the README's in place. No verdict
  changed. Three wait (Gates).
- **R0's verdicts.** [R0](../reports/r0-wang-zhang-2026/report.md) re-tested
  eight claims at L2, five seeds per agent in three setups, under a post hoc
  pre-registration: ✗ for DDPG's 55.5% annual return; ◐ for the Sharpe ratios
  of DDPG, TD3, SAC, PPO and A2C; ? for the LSTM's maximum drawdown and Sharpe
  ratio. No agent beat 1/N with p < 0.05.
- **What R0 did not test**, by its own Deviations: no L1 replication (2); 1/N
  instead of the S&P 500, so no alpha or beta against the index (3); its LSTM
  rows ran the lab's forecaster, not the paper's pipeline (5); rolling
  retraining, leveraged LSTM, cumulative return, and the return and drawdown
  figures of TD3, SAC, PPO and A2C (8).
- **The 2021 notebooks** left `main` in `0feaad7` (#84, 2026-10-13) and remain
  in git history ([`docs/toolkit.md`](../docs/toolkit.md), "Changes from the
  2021 version"), where A0 reads them.
- **Data.** No licensed equity data is recorded as bought: P0.6 (Sharadar
  Prices) has no written confirmation or purchase recorded, and it covers
  prices only. No source in the repository or its data plan supplies historical
  index membership or market capitalisation, so the point-in-time universe
  stays open, and v2 names it as open. A0 needs no data beyond committed
  records.

## Shape: one replacement

Title, decided 2026-11-29: *Deep Reinforcement Learning for Equity Trading:
Corrections and a Multi-Seed Re-Examination*. It keeps v1's opening words for
readers who reach the paper by its bare identifier, and names no method that
v2 does not test.

| Version | Contents, by category | Needs | Gates | Posts |
| --- | --- | --- | --- | --- |
| arXiv v2 | Corrections to v1, each traced to committed records; R0 restated as post hoc evidence, read by the rules of A0's registration; reference points from committed records; a claim table giving every v1 claim its v2 status, with untested claims marked untested | no runs and no new data; A0 (under 0.2 CPU-h) | A0's registration merged as R7 before its code, and A0's outputs in the text; arXiv's written answer | by 2027-01-04, and earlier once both gates pass |

**Untested, and said so.** Forward retraining, the method in v1's title, and
the other claims R0 did not test (above) stay untested, and v2 says so. A0's
readings of some of their values are post hoc and do not test them. There is
no v3: v2 is the version P2.6 posts (Not pursued).

**Data window.** v2's evidence on v1's claims rests on sessions from 2000 to
2020. Its test window is v1's, 2019-01-02 to 2020-12-31 (505 sessions), which
v1 and R0 scored and A0 re-reads. The survivorship-free ETF and crypto tasks,
tested through 2025-12-31, enter at most as one paragraph of supporting
evidence (above). Stage 2's runs on later sessions were dropped (Not
pursued): E8, E8-B, E8-10k and E8-D on 2021-07-01 to 2025-12-31, and E8-P,
which would have refitted the agents through a 2027 freeze and scored the
sessions after it on the live track.

**Why soon.** The bare identifier resolves to the latest version, so v1, with
the 55.5% headline that R0 marks ✗, stays the version of record until v2
replaces it.

The owner holds the decisions, every merge and the posting.

Bicheng Wang will prepare v2 as its sole author. The revision will credit
Bicheng Wang and Xinyi Zhang for the original study and describe their
contributions. The inquiry to arXiv support below will ask what confirmation
is required to replace a jointly authored v1 with a sole-author v2.

## Gates before v2 posts

1. **A0's registration before its code, as R7.** The registration,
   [`reports/r7-wang-zhang-retest/preregistration.md`](../reports/r7-wang-zhang-retest/preregistration.md),
   is registered on 2026-11-29 in its own docs-only pull request, with the
   planning observations it cites by hash in
   `reports/r7-wang-zhang-retest/prereg-observations/`. A0's code follows in a
   code pull request, and its outputs in a third, after the run
   ([`lab-protocol.md`](lab-protocol.md), Pre-registration). After the
   registration merges, only a dated addendum merged before the run may settle
   a choice the code finds open; it changes no claim, reading rule, family,
   input or number of resamples. v2 does not post without A0's outputs.
2. **arXiv's written answer.** The inquiry asks what confirmation is required
   to replace a jointly authored v1 with a sole-author v2 (#158); it also asks
   about the replacement procedure and the cross-lists (row 23). It goes to
   arXiv support in writing by 2026-12-04. v2 posts only after the written
   answer arrives, and follows it.

**Corrections that still wait.** Three of the 26. "v1" added to the
repository's citations of 2609.31870 merges when v2 posts, because the bare
identifier then resolves to v2 (the citation PR). The pointer from R0's rows
in the verdict table to R7 merges with A0's outputs. The third is [to be
completed by the authors]. R0's `preregistration.md` and `claims.json` are not
edited.

**Wording.** v1 and R0 scored 2019–2020, and A0 re-reads records that have
been examined before, so every A0 reading is post hoc. v2 and R7 call A0
"registered before its code", never "pre-registered" or "confirmatory", and
mark each result registered (commit, date) or not. R7's registration keeps the
protocol's file name, `preregistration.md`.

## A0, report R7

| What it computes | From which committed records | Fits | Compute |
| --- | --- | --- | --- |
| What can be said about v1 from committed records alone, every reading post hoc: the trace of v1's Tables 3 and 4 to the stored 2021 outputs, with the DDPG (retrained) drawdown erratum; the 2021 run history and trial counts; R0's seed distributions against v1's printed values; each seed-averaged series against 1/N; paired standard errors, smallest detectable effects, power and minimum track record; deflated Sharpe ratios over a grid of trial counts; reference points, the dollar value of the 100-share cap and the benchmark the 2021 code used; conversions between alpha conventions; the comparative readings ("highest", "better balance") | R0's evidence (`summary.json`, the per-run file and the daily account values of its 50 runs in setups A and B), the setup C records under `leaderboard/historical/paper-2021/` and the 2021 notebooks in git history, each checked by sha256 or blob id; v1's printed values, transcribed once into a committed file and checked against v1's arXiv source | 0 | under 0.2 CPU-h |

A0 trains nothing, runs no backtest and downloads nothing. Its readings are not
verdicts: they go to `readings.json`, not `claims.json`, and R0's verdicts,
`preregistration.md` and `claims.json` stay as they are. A0 runs
single-threaded on the M5 laptop, beside other runs; CI checks its outputs,
and they fill the paper's A0 placeholders, which
[`CHANGES.md`](../docs/paper/CHANGES.md) lists.

## Code and data A0 needs

A0's three pull requests come in this order, each on its own; code merges
after the registration it serves ([`lab-protocol.md`](lab-protocol.md),
Pre-registration). The paper's source is public as a draft from 2026-11-29.

| Item | When |
| --- | --- |
| R7's registration, `reports/r7-wang-zhang-retest/preregistration.md`, with the planning observations it cites by hash in `reports/r7-wang-zhang-retest/prereg-observations/` | first, in a docs-only pull request: registered 2026-11-29 |
| A0's scripts in `reports/r7-wang-zhang-retest/evidence/a0/` (the input manifest, v1's cells, the extraction of the 2021 records from git, the statistics, the runner, the figures and the reproduction commands), their tests in `tests/`, and a CI job, `a0`, that runs them on the lock with full history | second, in a code pull request |
| A0's outputs: manifest, extracted history, summary, readings, tables and figures, from one run and a repeat in a second fresh checkout at the same commit that matches it byte for byte, run times and log aside | third, after the run; the pull request's message records the code commit, the registration's commit and the hashes of both runs |
| The paper's source under [`docs/paper/`](../docs/paper/README.md), which the site's publication globs leave out (`docs/site_hooks.py`, `SOURCES`); `.gitignore` keeps the built PDF and tectonic's by-products (`.aux`, `.bbl`, `.out`, `.xdv`, `.tar.gz`) out of git, a rule added with the drafts on 2026-11-29 | public as a draft from 2026-11-29 (#159); final when v2 posts |

Nothing is downloaded, and no licensed data, API spend or large-memory host is
needed. Every input is a committed file, checked by sha256, or a git object of
the 2021 history, so A0 needs a full clone, never a shallow one. v1's arXiv
source is checked once by hash and is not committed. The statistics use numpy
and the standard library on the `requirements.txt` lock; the figures add
matplotlib.

## Timeline

The first two rows are a record; the other dates are proposals.

| Dates | Work | Beside it |
| --- | --- | --- |
| 2026-11-29 | This record: whiteboard rows 13 to 16 decided ([`decisions.md`](decisions.md), 2026-11-29); this plan, the whiteboard and the paper's text, change list and README under `docs/paper/` brought into line; the stage-2 registration drafts and the draft `decisions.md` entry removed from `docs/paper/drafts/` | – |
| 2026-11-29 | R7's registration in its own docs-only pull request: the A0 draft brought into line with these decisions and registered as `reports/r7-wang-zhang-retest/preregistration.md`, with its observation files; whiteboard row 24 opened for its D11 | – |
| 2026-12-01 | Rows 17, 18 and 24 decided; row 23 and the written inquiry to arXiv remain open | R1 published and the R2 pre-registration due 12-01 |
| 12-07 → 12-18 | A0's code pull request; the A0 run and its repeat; the outputs pull request. No v2 work on 12-15 | R4 gate and R5 L1 on 12-15 |
| 12-21 → 01-02 | The paper's placeholders filled: A0's values and commits in the text, the other placeholders closed; the citation PR prepared | R5's L2 holds the laptop from 12-22 to 2027-01-15 |
| On arrival | arXiv's written answer; v2 follows it | – |
| **By 2027-01-04 (Mon)** | **Post v2 (arXiv)**, and merge the citation PR. v2 can post earlier, as soon as both gates have passed | R2 published 01-05 |

## Risks

| Risk | Mitigation |
| --- | --- |
| arXiv's answer is late, or asks for more than the plan covers | v2 waits for the written answer and follows it |
| An A0 script or output reaches `main` before R7's registration | The registration merges first, in its own pull request; if any A0 code or output precedes it, A0 is labelled "unregistered", as its registration states |
| R0's `analyze.py` no longer rewrites its committed outputs at A0's code commit, after later changes to `rl/bench` | A0 re-runs it first. A change in a field A0 reads stops the run; any other change is reported as a finding about R0, and A0 continues on the hash-pinned files |
| A0's values differ from the planning values the draft shows | The text that rests on them changes with them before v2 posts; every number comes from A0's outputs, none is typed by hand |
| CI's re-run of A0 on another platform differs in the last digits | The laptop outputs stay canonical, within the tolerances A0's registration states; a CI failure is reported |
| December also holds R1 (12-01) and the R4 gate (12-15) | R7 is an explicit analysis-only exception to the monthly report cap; A0 needs no fits and v2 can post as late as 2027-01-04 |
| An error is found in v2, in A0's outputs or in the corrections | Fixed, recorded under Corrections with the date, and its finder credited, before v2 posts ([`lab-protocol.md`](lab-protocol.md), Authors) |

## Not pursued

Dropped on 2026-11-29 with stage 2 ([`decisions.md`](decisions.md)): the
runs that the stage-2 registration draft set out, with the core
E3-0, E1, E1-10k, E8 and E8-B (894 fits, 97.27 CPU-h on the laptop), the
optional items E1-S, E1-L, E11, E8-10k and E8-D, and the items beside the core
(R-S1, E4, E2, E3-0P and E8-P); v3, which would have reported them; and the
second notice. The forecast strategy is not re-tested (E5), and the point-in-time
universe (E9) stays open. The design, with its compute, code, timeline and
risks, is on record in #159 and in the private notes. A retraining test would
need its own registration and plan item.
