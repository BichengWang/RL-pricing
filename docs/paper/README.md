# Paper draft: arXiv v2 of Wang & Zhang, 2609.31870

Every file here is a draft, published on 2026-11-29 and not yet posted to
arXiv. The plan is P2.6 in [`.plan/paper-v2.md`](../../.plan/paper-v2.md); the
drafts are public ahead of the co-author notice by the owner's decision of
2026-11-23 ([`.plan/decisions.md`](../../.plan/decisions.md)). Nothing in them
is decided: rows 13 to 23 of [`WHITEBOARD.md`](../../WHITEBOARD.md) are open,
and every draft follows the recommended option of each row. Dates are the
plan's proposals.

## Files

| File | What it is |
| --- | --- |
| [`main.tex`](main.tex) | The stage-1 paper, the draft of arXiv v2: corrections to v1, R0 restated as post hoc evidence, the claim ledger. 28 pages as built |
| [`references.bib`](references.bib) | Its bibliography, 69 entries |
| [`CHANGES.md`](CHANGES.md) | What changes from v1, by part and claim by claim; the arXiv Comments line; the placeholders and what fills each |
| [`drafts/a0-registration.md`](drafts/a0-registration.md) | The analysis-only registration (A0), to merge as `reports/NEW-ID/a0-registration.md` |
| [`drafts/stage2-registration.md`](drafts/stage2-registration.md) | The registration of the stage-2 runs, to merge as `reports/NEW-ID/preregistration.md` |
| [`drafts/stage2-claims.json`](drafts/stage2-claims.json) | Its `claims.json`: 48 claims, every verdict null. A JSON file carries no banner; the registration's banner covers it |
| [`drafts/decisions-entry.md`](drafts/decisions-entry.md) | The P2.6 entry for `.plan/decisions.md`, with the edits to `.plan/` and `WHITEBOARD.md` that follow from it |

Each file under `drafts/` opens with a banner: it is not a registration, or a
decision, until it merges in its own pull request. `NEW-ID` is the new
report's id, which is not named yet. Nothing under `docs/paper/` is on the
site: `docs/site_hooks.py` publishes only the top level of `docs/`.

## Build

```text
cd docs/paper
tectonic main.tex
```

This writes `main.pdf`, which is not committed (`.gitignore`). The source
builds with tectonic; a guard on line 1 keeps `\pdfoutput=1` for pdfLaTeX on
arXiv, which has not been tested. With `\drafttrue` (line 56), placeholders
print in red, planning values carry a mark, and text left to the authors
prints in blue as "[to be completed by the authors]". Set `\draftfalse`
before posting.

## Placeholders

[`CHANGES.md`](CHANGES.md) lists every placeholder and what fills it.

- **The analysis-only registration's outputs.** `A0-REG` and `A0-REG-DATE`
  when A0's registration merges; `A0-CODE` and `A0-OUT` when its code and
  outputs merge; `A0:T7`, `A0:T7-MDE`, `A0:F1N-min-p`, `A0:F1N-holm-count`,
  `A0:T9`, `A0:T10` and the `[A0]` cells of Tables 9, 14 and 15 from the A0
  run. Until then the abstract, Section 6.2 and Table 8 show planning values,
  marked.
- **The registered runs.** `S2-REG` is the commit of the merged stage-2
  registration; v2 cites it and reports none of its results. The runs fill
  `ours`, `ci95` and `verdict` in `stage2-claims.json`, and their results go
  to the new report and v3. The registration's data hashes, code commit and
  throughput rates (`[HASH:…]`, `[C:CODE]`, `[P5:RATES]`) come in the addendum
  before the first fit; `[K21]`, `[MDE-BOOT:E8]`, `[REF:equivalence]` and
  `[LINES]` are due before it merges.
- **Others.** `NEW-ID`, `DATE-V2`, `AFFILIATION-BW`, `CS230-ARCHIVE`,
  `DECISION-D11`, `DATE-KAGGLE` and `CHECK-GRADZKI`.

## Venue

arXiv only for now. v2 replaces v1 under the same identifier; v3 follows the
registered runs. The venue question is settled before P3.1's drafting opens
on 2027-04-01. If either paper goes to an archival venue, the other does not
reuse its results.

## Steps left to the owner, in order

1. Decide rows 13 to 16 (proposed by 2026-11-30). Under row 14, name the new
   report's id and replace `NEW-ID` in every file here.
2. Decide row 23, then send the questions to arXiv support in writing
   (proposed by 2026-12-04). Stage 1 posts only after the written answer.
3. Decide rows 17 to 22 (proposed by 2026-12-06), and bring the drafts into
   line with every choice.
4. Send the co-author notice with every file here, the evidence and the
   reproduction commands (proposed for 2026-12-07; fallback 2026-12-14).
5. Promote the registration drafts 14 days after the notice, each in its own
   docs-only pull request, in the order of gate 3: the `decisions.md` entry;
   `a0-registration.md`, with its observation files in
   `reports/NEW-ID/prereg-observations/`; `stage2-registration.md` with
   `stage2-claims.json`. Each draft leaves `drafts/` when it merges.

A0's code, run and outputs then fill the A0 placeholders, and stage 1 posts as
arXiv v2 (proposed 2027-01-04).
