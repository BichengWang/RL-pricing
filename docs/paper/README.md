# Paper draft: arXiv v2 of Wang & Zhang, 2609.31870

Every file here is a draft, published on 2026-11-29 and not yet posted to
arXiv. The plan is P2.6 in [`.plan/paper-v2.md`](../../.plan/paper-v2.md); the
drafts are public by the owner's decision of 2026-11-23
([`.plan/decisions.md`](../../.plan/decisions.md)). On 2026-11-29 the owner
decided rows 13 to 16 of [`WHITEBOARD.md`](../../WHITEBOARD.md) (the entry of
that date in `decisions.md`): v2 only, on existing evidence, with no new runs;
the report id `r7-wang-zhang-retest` (R7), which holds only the analysis-only
re-reading from committed records (A0); the title; and no further wait before
A0's registration merges and v2 posts. Rows 19 to 22 are moot. Rows 17, 18
and 23 are open, and the drafts follow the recommended option of each. Row
24, on per-ticker values, is open too (step 3 below). Future dates are the
plan's proposals.

## Files

| File | What it is |
| --- | --- |
| [`main.tex`](main.tex) | The paper, the draft of arXiv v2: corrections to v1, R0 restated as post hoc evidence, the claim ledger. 28 pages as built |
| [`references.bib`](references.bib) | Its bibliography, 71 entries |
| [`CHANGES.md`](CHANGES.md) | What changes from v1, by part and claim by claim; the decisions it records and the choices it assumes; the arXiv Comments line; the placeholders and what fills each |
| [`reports/r7-wang-zhang-retest/preregistration.md`](../../reports/r7-wang-zhang-retest/preregistration.md) | Not in this folder: the analysis-only registration (A0) that `main.tex` cites, R7's registration, registered on 2026-11-29 in its own pull request with the observation files it cites by hash (`reports/r7-wang-zhang-retest/prereg-observations/`). Its draft was `drafts/a0-registration.md`; `drafts/` holds nothing now |

The registration is on the site with the other reports. Nothing under
`docs/paper/` is: `docs/site_hooks.py` publishes only the top level of
`docs/`.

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

- **The analysis-only registration's outputs.** `A0-REG` and `A0-REG-DATE`:
  the merge commit and date of A0's registration (registered 2026-11-29);
  `A0-CODE` and `A0-OUT` when its code and outputs merge; `A0:T7`,
  `A0:T7-MDE`, `A0:F1N-min-p`, `A0:F1N-holm-count`, `A0:T9`, `A0:T10` and the
  `[A0]` cells of Tables 9, 14 and 15 from the A0 run. Until then the abstract, Section 6.2 and Table 8 show planning values,
  marked.
- **Others.** `DATE-V2`, `AFFILIATION-BW`, `CS230-ARCHIVE` and
  `DECISION-D11`.

## Venue

arXiv only for now. v2 replaces v1 under the same identifier. The venue
question is settled before P3.1's drafting opens on 2027-04-01. If v2 or P3.1
goes to an archival venue, the other does not reuse its results.

## Steps left to the owner, in order

1. Decide rows 17, 18 and 23: whether to publish the research notes (row 17);
   whether R7's analysis-only work in December, beside R1, is an exception to
   the one-report-a-month cap (row 18; recommended: an explicit exception);
   the arXiv categories and licence (row 23).
2. Send the questions to arXiv support in writing: what confirmation it
   requires to replace the jointly authored v1 with a sole-author v2, and
   row 23's questions on the cross-lists. v2 posts only after the written
   answer, and follows it.
3. Give the rulings and the text the drafts leave open: B. Wang's affiliation
   for this version (`AFFILIATION-BW`); where the 2021 course report is
   archived with its sha256 (`CS230-ARCHIVE`); whether per-ticker cap values
   may be printed (`DECISION-D11`; WHITEBOARD row 24), before A0's code pull
   request; and the text marked "[to be completed by the authors]", which
   [`CHANGES.md`](CHANGES.md) lists.
4. A0's code and run, each in its own pull request after A0's registration,
   `reports/r7-wang-zhang-retest/preregistration.md` (registered 2026-11-29);
   its outputs fill the `A0` placeholders.
5. Post v2 once A0's outputs are in and arXiv has answered: fill `DATE-V2`,
   set `\draftfalse`, remove every mark and rebuild.
