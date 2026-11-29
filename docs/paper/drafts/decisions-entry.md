# Draft: the P2.6 entry for `.plan/decisions.md`, and the edits that follow from it

> **Draft, published 2026-11-29.** This is not a decision until its entry
> merges into [`.plan/decisions.md`](../../../.plan/decisions.md) in its own
> pull request. The decisions it assumes are still open on the whiteboard
> ([`WHITEBOARD.md`](../../../WHITEBOARD.md), rows 13 to 23), and its dates are
> the proposals of [`.plan/paper-v2.md`](../../../.plan/paper-v2.md). It was
> written before the drafts were published: where it says that no draft is on
> GitHub before 2026-12-21, the `decisions.md` row of 2026-11-23 overrides it.
> Its Old blocks quote `main` at `3d3b390`. `.plan/paper-v2.md`,
> `.plan/decisions.md` and `WHITEBOARD.md` changed on 2026-11-29, and seven
> blocks no longer match them (P-10 at lines 3–10, 88–90, 132, 231, 235 and
> 236 of `3d3b390`, and W-1); the blocks for those files are redone before the
> entry merges.

Draft of 2026-11-23. Nothing in it is decided. It is written on the
recommended option of every P2.6 question, so that the owner can strike any
option not chosen. It goes to the co-author with the notice and merges on
2026-12-21 as the first of the three docs-only pull requests
(`.plan/paper-v2.md`, Gates 1 and 3). The new
report's id is not chosen; it is written `NEW-ID` throughout. Old texts are
quoted from `main` at `3d3b390` (#157, the P2.6 proposal); each was checked to
occur exactly once there. Check them again against `main` before applying
them, because `WHITEBOARD.md` and the phase files change often.

The file has six parts: the assumed decisions; how to apply the change; the
entry itself; a note per line on what changes under another option; the edits
elsewhere in `.plan/` and `WHITEBOARD.md`; and the sources and placeholders,
which stay out of the pull request.

## Assumed decisions

Each line of the entry rests on these recommendations. "Row" is a row of
`WHITEBOARD.md` (P2.6 section, at `3d3b390`); a line with no row rests on the
private notes, which are not in the repository.

| Line | Recommendation relied on | Row |
| --- | --- | --- |
| 1 | (c) two replacements under one title: v2 on existing evidence on 2027-01-04, v3 after the registered runs | 13 |
| 1 | v2 and v3 on arXiv only; the venue settled before P3.1's drafting opens on 2027-04-01 | – |
| 1 | The primary calendar, not the fallback: notice 2026-12-07, merges 2026-12-21, v2 on 2027-01-04 | 16, 18 |
| 2 | (c) a new report id named by the owner (`NEW-ID`), with its own registration, `claims.json` and `reply.md`; R0's verdicts, `preregistration.md` and `claims.json` untouched | 14 |
| 3 | (b) *Deep Reinforcement Learning for Equity Trading: Corrections and a Multi-Seed Re-Examination*, held for v2 and v3 | 15 |
| 4 | (b) one notice on 2026-12-07 with every draft; a second 14-day notice from 2027-02-22 | 16 |
| 4 | The author list of v2 and v3: B. Wang as sole author, crediting both authors for the original study, as `.plan/paper-v2.md` proposes; arXiv support is asked what confirmation the byline change needs | – |
| 4 | A bounded objection procedure: verbatim, each point answered within 14 days, errors fixed and credited first | – |
| 5 | (a) stage 2 inside P2.6; `NEW-ID` and v3 on 2027-03-08 under a one-month waiver of the cap; cut-off 2027-03-22 | 18 |
| 5 | A0's December work as an explicit exception to the cap, in the same entry as the waiver | 18 |
| 6 | No default: the authorship facts are [to be completed by the authors] | – |
| 7 | One set of verdict rules for the stage-2 registration, declared as deviations from the protocol, the protocol's symbol printed beside | – |
| 8 | 2021 levels for E1, E1-10k and R-S1; F_8L for E8; F_8 only for E8-B and the passive references; anchor tolerance 1e-6 | 21 |
| 9 | (a) the technical defaults accepted as a bundle | 21 |
| 10 | (a) `terminated=True` frozen for every stage-2 run, changed afterwards as its own step | 22 |
| 11 | (a) the point-in-time universe deferred and stated as open | 19 |
| 12 | (b) no LSTM re-test in v2 or v3; its comparative claims withdrawn, its rows kept as relabelled records | 20 |
| 13 | (b) what v2, v3 and `NEW-ID` cite is committed with its sources in `reports/NEW-ID/evidence/` | 17 |
| 14 | (b) cs.LG kept, q-fin.TR added, cs.MA dropped on request, CC BY 4.0 for v2 | 23 |
| 15 | No default: [to be completed by the authors] | – |

Also assumed, and not taken from any row or item [INFERENCE]:

- **One entry, fifteen lines.** `paper-v2.md` and the design call it "one
  `decisions.md` entry". The file keeps one decision per row, so the entry is
  drafted as fifteen rows of one date, merged in one pull request. They can be
  collapsed into fewer rows without changing their content.
- **E1-10k and E8-10k.** These are the ids of the design, of the experiment
  specifications and of the stage-2 registration, which fixes the ids.
  `paper-v2.md` uses them too from 2026-11-29.
- **P1.9** is the next free id in `phase-1-first-reports.md`.
- **P3.3 becomes R7 and R8.** That holds if `NEW-ID` is not a numbered
  report. If the owner names it R7, P3.3 becomes R8 and R9.
- **The authorship facts** are [to be completed by the authors] in this
  draft, and merge with it.

## How to apply

One docs-only pull request on 2026-12-21, opened only after the 14 days of the
notice, the first of the three in Gate 3's order. It changes:

1. `.plan/decisions.md`: the fifteen lines below, inserted directly under the
   table's header row, above the 2026-11-23 row (the file is newest first).
2. `.plan/phase-2-live-verdicts.md`: the P2.6 row and the exit criteria (P-1,
   P-2).
3. `.plan/phase-1-first-reports.md`: a P1.9 row for the December preparation
   and one exit criterion (P-3, P-4).
4. `.plan/README.md`: the calendar, the "Maintainer time" risk and the file
   table (P-5 to P-7).
5. `.plan/phase-3-authority.md`: P3.3's stale "R6 and R7" and one sentence on
   P3.1 (P-8, P-9).
6. `.plan/paper-v2.md`: its status line, the words that called it a
   proposal, and every reference to a whiteboard row that this pull request
   removes (P-10).
7. `WHITEBOARD.md`: the P2.6 section removed, and row 8 updated (W-1, W-2).

If the fallback calendar applies, every December date of the notice and of A0
moves by seven days: the notice to 2026-12-14, every "2026-12-21" in this file
to "2026-12-28" (the entry's date column included), A0's run to 2026-12-29 →
12-30 and its supplement to the co-author to 2026-12-30, and the code PRs to
2026-12-29 → 2027-01-15. v2 then posts on 2027-01-11. The stage-2 dates do
not move. The P1.9 row (P-3) and the calendar bars `p26a` and `p26b` (P-5)
change with them.

Before merging: fill every `[OWNER:…]` blank, replace `NEW-ID`, strike the
lines the owner did not choose, and apply the entry and each "New" block in
place of its "Old" block. Nothing else in this file goes into the pull
request.

## The entry

Insert under the header row of the table in `.plan/decisions.md`:

```markdown
| 2026-12-21 | **P2.6 becomes two arXiv replacements of 2609.31870 under one title** ([`paper-v2.md`](paper-v2.md)). Stage 1, arXiv v2, posts on 2027-01-04 (fallback 2027-01-11) with no runs and no new data: corrections to v1, each traced to committed records; R0 restated as post hoc evidence, read by the rules of an analysis-only registration (A0); a claim table that marks every untested claim untested; and the stage-2 registration cited by commit, with no promise that it will run. Stage 2, arXiv v3, posts on 2027-03-08 (latest 2027-03-29) with report `NEW-ID`: runs registered before they start, on v1's 2019–2020 window and on 2021-07-01 to 2025-12-31, alpha and beta against SPY (E4), and the L1 re-run of the 2021 code (E2) if its container works. Stage 1 is written to stand alone as the final version. v2, v3 and `NEW-ID` say "registered before the runs", never "pre-registered", except for E8-P. v2 and v3 stay on arXiv only; the venue question is settled before P3.1's drafting opens on 2027-04-01, and if either paper goes to an archival venue, the other does not reuse its results. The lines of this date were decided on [OWNER:date-13-16] (scope, report id, title, notice) and [OWNER:date-17-23] (the others), and are recorded after the co-author notice period, which deferred "change `decisions.md` first" by three weeks | Owner's call on the P2.6 proposal of 2026-11-22. The bare identifier resolves to the latest version, so v1, with the 55.5% headline that R0 marks ✗, stays the version of record until it is replaced. R0 did not test forward retraining, the method in v1's title (its Deviation 8), and only runs can settle it. Stage 1 needs no laptop time, which R1's runs and then R5's L2 hold until 2027-01-15. One replacement in March would leave v1's abstract up about nine more weeks | The co-author asks for a single replacement, or arXiv's written answer makes a second replacement harder than one. `NEW-ID` is not published by 2027-03-22: a line here closes P2.6 on stage 1 and makes stage 2 its own plan item |
| 2026-12-21 | **The new runs get a new report, `NEW-ID`, not an R0 addendum and not R7.** `reports/NEW-ID/` holds its own `preregistration.md`, a `claims.json` with null verdicts until it is scored, `report.md` and `reply.md`; A0's registration (`a0-registration.md`), its planning observations (`prereg-observations/`) and its scripts (`evidence/a0/`) sit there too. R0's `preregistration.md` and `claims.json` are not edited. When `NEW-ID` is published, its `claims.json` names the R0 claims its verdicts supersede, and one line outside the generated verdict table points from R0's rows to it. P3.3's reports from nominations become R7 and R8 ([`phase-3-authority.md`](phase-3-authority.md)) | R0 is published under a post hoc pre-registration; claims added by an addendum could never shed that label. `tests/test_bench_verdicts.py` pins R0's eight claim ids. R6 is already the live LLM portfolio report, so P3.3's "R6 and R7" needed renumbering in any case, and a new "R7" would collide with its second report | — |
| 2026-12-21 | **Title of v2 and v3:** *Deep Reinforcement Learning for Equity Trading: Corrections and a Multi-Seed Re-Examination*, set at v2 and held at v3 | v1's title (`CITATION.cff`) names forward retraining, which R0 did not test (its Deviation 8). The new title keeps v1's opening words for readers who reach the paper by its bare identifier, names no method that v2 does not test, and stays true if P2.6 closes on stage 1 | The co-author asks to keep v1's title |
| 2026-12-21 | **Co-author notice for P2.6: one notice to Xinyi Zhang on 2026-12-07 with every draft attached, and 14 days before the registrations merge and v2 posts; a second 14-day notice from 2027-02-22 for `NEW-ID` and v3.** The first carries the stage-1 text with a claim-by-claim change list, the A0 and `NEW-ID` registrations, the corrections to R0 and the README, this entry in draft, the evidence and the reproduction commands. The drafts are public from 2026-11-29 (the entry of 2026-11-23), and 23 of the 26 corrections merged that day; no registration merges before 2026-12-21. A change to a verdict rule, family or arm during the 14 days restarts them for the registration; any other change goes to her as a dated supplement, as A0's outputs do on 2026-12-23. The author list of v2 and v3: [to be completed by the authors]. Stage 1 posts only after arXiv's written answer. An objection is recorded verbatim and each point is answered within 14 days. An error she identifies is fixed and credited first. Her reply, or "no reply by <date>", is printed in `reports/NEW-ID/reply.md` | The protocol gives co-authors of the lab's own work seven days before publication ([`lab-protocol.md`](lab-protocol.md), Authors) and does not mention a revision of the lab's own paper. The R0 notice of 2026-11-01 23:19 UTC came about seven hours before the announcement, and its `reply.md` recorded no reply when P2.6 was proposed. A pull request with the `auto-merge` label merges within a minute, so the 14 days run before any registration pull request is opened | She points to an error or objects: the procedure above runs before the stage posts. arXiv's answer asks for more than this covers: stage 1 follows the answer |
| 2026-12-21 | **Stage 2 stays inside P2.6. `NEW-ID` is published and v3 posted on 2027-03-08, under a one-month waiver of the one-report-a-month cap for March 2027. A0's registration, run and outputs in December 2026 are an explicit exception to the cap.** `NEW-ID`'s laptop runs start on 2027-01-16; optional items start only by 2027-02-01; the registered cut-off is 2027-02-07; scoring runs once; the second notice goes out on 2027-02-22. If `NEW-ID` is not published by 2027-03-22, a line here closes P2.6 on stage 1 and makes stage 2 its own plan item; the latest stage-2 posting inside P2.6 is 2027-03-29 | The laptop is free only after R5's L2 on 2027-01-15, and runs, scoring and a 14-day notice cannot fit in February. April is outside P2.6's window (Phase 2 ends 2027-03-31), and P3.3 schedules a report on 2027-04-15. Without P2.6, the cap is already exceeded in January (R2 on 2027-01-05, R5 on 2027-01-26) and in March (R6 on 2027-03-01, R4 on 2027-03-15); this adds `NEW-ID` to March and nothing to January. Stage 1 is a paper version, not a report. The cap's stated purpose is maintainer time ([`README.md`](README.md), Risks), and A0 needs owner review in the month of R1 (2026-12-01) and the R4 gate (2026-12-15), so the exception is recorded rather than argued as "evidence, not a report" | The laptop is not free on 2027-01-16: the registered cut-offs apply, and no date moves |
| 2026-12-21 | **Authorship facts behind the author note of v2 and v3.** [to be completed by the authors]. The author note of each version says that B. Wang carried out the 2026 re-analysis (v3's note adds the new runs) and takes sole responsibility for that version's corrections and conclusions, and that "we" in v2 and v3 refers to B. Wang | [to be completed by the authors] | [to be completed by the authors] |
| 2026-12-21 | **`NEW-ID`'s verdict rules deviate from the protocol's table, as its registration declares, and every verdict prints the protocol's symbol beside it.** v1's single-run values are judged by a prediction interval for one draw from the seed distribution: ✗ only if v1's value lies outside it on the favourable side (either side, for beta) and beyond every seed; ✅ only if it lies inside, the arm beats 1/N after Holm, and the per-seed mean also shows an edge, for every cell, drawdown and beta included; ◐ otherwise; ? below 10 seeds. Signed retraining claims use one partition on both windows: ✅ needs a Holm-significant seed-paired difference with v1's sign, v1's claimed change inside the 95% seed interval, and significance over dates; such a difference that lacks either of the other two is ◐, labelled "exceeds" when the interval lies wholly beyond v1's change; without such a difference the claim is ✗ ("size not supported", whatever the sign) if v1's change lies outside the interval and ? if it lies inside, and the result is labelled a bounded or unbounded null against the registered smallest detectable effect. TD3's "essentially unchanged" is an equivalence test with margins of ±1.49 pp of annual return on 2019–2020 and ±2.14 log points a year on 2021–2025, stated in advance as out of reach. v1's composite retraining claim is ✅ only if every agent's part is, so it cannot be ✅. Primary metrics: annual return on 2019–2020, v1's metric; on 2021–2025, the annualised log-return difference over the four retrained years, with v1's claims translated into that unit under a stated assumption. Baseline tests use the seed-averaged series. A control that trades each agent's untrained network decides which agents a general statement about retraining may name | v1's values are single runs, so each is judged by where one run can fall, not by an interval for the seed mean. ✗ also needs v1's value beyond every seed, which keeps the chance of a false ✗ at most 1/(n + 1) for n seeds. The protocol's table gives no verdict for a change in the claimed direction that is larger than claimed, and does not say how ◐'s "shrinks by more than half" is measured. On 2021–2025, 89% of the returns fall in retrained slices, against 50% in v1's design, so v1's sizes are compared in a per-year unit | — (after the registration merges, a dated addendum before the first fit may settle an implementation detail, never a verdict rule) |
| 2026-12-21 | **Price basis of `NEW-ID`'s runs.** On 2019–2020 (E1, E1-10k, R-S1) the runs use 2021 levels: one fresh hashed download, scaled by one constant per ticker to the closes the 2021 notebooks used (`848a611`), with T's dividends before 2022-04-11 divided by 1.324 if the download still split-adjusts T's prices on that date but not its earlier dividends. E8 runs on F_8L: one download of 2000-01-01 to 2026-01-01, back-adjusted to its last row, T corrected the same way, and scaled by one constant per ticker to the same 2021 closes, so that no level carries a split or dividend dated inside E8's window. F_8, the same file without the constants, is used only by E8-B and by the passive references on E8's window, with its look-ahead declared. Each ticker's constant must hold within 1e-6 relative on every anchor date, or the runs stop, with no substitution. Prices are recorded by hash and download date and never committed | The share environment reads price levels, not only returns, and its 100-share cap is in shares, so the level sets the cap's dollar value. F_8's levels before 2021-07-01 encode the window's own splits and dividends, in both arms. F_8L keeps the pre-split scale after each split inside the window (AMZN at 20 times its as-traded price after 2022-06-06; NVDA at 4 times after 2021-07-20 and 40 times after 2024-06-10), so E8's comparison with 1/N is labelled "conditional on the cap regime of F_8L". The basis was chosen on information timing, by people who know which names split, so E8-B measures its effect on the retraining contrast | Environment code for as-traded prices with split-adjusted holdings exists: a later version may use it |
| 2026-12-21 | **`NEW-ID`'s technical defaults are accepted as a bundle.** 20 seeds for E1, E1-10k and E8 (E8 in two blocks of 10, with a 10-seed fallback); 10 for E8-B, E1-S's training arm, E1-L, E8-10k and E8-D; 5 for E11. Yearly retraining slices, with holdings carried across each boundary. The share environment without the turbulence rule. Deterministic evaluation, with sampled actions as a zero-fit replay for A2C, PPO and SAC. 1/N as the primary baseline; SPY total return for alpha and beta. A risk-free rate of 0, and T-bill excess returns as well for E8. Every L2 run on the M5 laptop; E2 attempted on GitHub Actions. The registered core (E3-0, E1, E1-10k, E8, E8-B) is 894 fits and 97.27 CPU-h (68.25 CPU-h with E8 at 10 seeds); the optional items add 392 fits and 53.46 CPU-h. After the registration merges, only a dated addendum merged before the first fit may settle an implementation detail: it names the code commit and data hashes and changes no claim, threshold, verdict rule, family, arm, seed, window or cut-off | The registration sets out each default with its reason. One platform for every L2 run keeps the bridge run (E3-0), E1 and E8 comparable. At 20 seeds the registered tests resolve v1's A2C and DDPG retraining effects on both windows and PPO's on 2021–2025; TD3's and SAC's are not resolved | A default that is a verdict rule, family or arm changes during the notice period: the 14 days restart for the registration |
| 2026-12-21 | **End of data stays `terminated=True` for every `NEW-ID` run**, declared in its registration. The change suggested for the share environment ([`WHITEBOARD.md`](../WHITEBOARD.md), row 8) is made after `NEW-ID`'s runs end on 2027-02-07, as its own step | The bridge run (E3-0) checks R0 setup B, which ran with `terminated=True`; a change between the bridge and E1 would break it | Another report needs the change before 2027-02-07 |
| 2026-12-21 | **No point-in-time universe in v2 or v3.** It is deferred to P3.1 or a later version, and both papers state it as open, with what it needs: dated index membership and market capitalisation. v1's 2021 list stays, labelled survivorship-biased by construction, and the 2021–2025 runs are labelled "post-selection, not researcher-blind" | No source in the repository or its data plan supplies historical index membership or market capitalisation. P0.6 (Sharadar Prices) covers prices only, with no written confirmation or purchase recorded. The share environment also needs every ticker on every session, which delisted names break | Membership and market-cap data with rights to publish derived results are bought |
| 2026-12-21 | **No re-test of the forecast (LSTM) strategy in v2 or v3.** v2 withdraws the LSTM's comparative claims and keeps its rows and Table 3 as relabelled records: an LSTM rule trading SPY alone, without fees, at leverage 1 and 2 | R0's two LSTM verdicts are ? because the LSTM it could run is not the paper's pipeline (its Deviation 5), and leveraged LSTM was not tested (Deviation 8). A re-test (E5) needs new driver code, and its compute has not been measured. v1 compares that rule, on SPY without fees, with 20 stocks traded at 0.1% a side | E5's driver exists and its compute is measured, for a later version |
| 2026-12-21 | **The research round's notes are not published as a set.** What v2, v3 and `NEW-ID` cite is committed with its sources in `reports/NEW-ID/evidence/`; vendor prices never are. The registrations merge from 2026-12-21 as planned; 23 of the 26 corrections merged on 2026-11-29 | Every cited number can then be checked from the repository ("Publish every result, including negative ones", 2026-10-12) | A reader or the co-author asks for a cited source that `evidence/` does not hold: it is added |
| 2026-12-21 | **arXiv metadata at v2: cs.LG stays primary, q-fin.TR is added, cs.MA is dropped if arXiv allows it, and v2 takes CC BY 4.0.** Questions on the replacement procedure and on the cross-lists go to arXiv support in writing ([OWNER:arxiv-sent]). The written answer is archived with `NEW-ID` | v1 is cs.LG, cross-listed to cs.AI, cs.CE and cs.MA; the paper is about equity trading and is not multi-agent. arXiv's help pages do not say whether a replacement can drop a cross-list or whether a q-fin cross-list needs an endorsement. Each version carries its own licence | arXiv's answer refuses a change: v2 follows the answer, and a line here records it |
| 2026-12-21 | **Public statements about v1.** [to be completed by the authors] | [to be completed by the authors] | — |
```

## What changes if the owner picks another option

| Line | Row | Other option, and what changes |
| --- | --- | --- |
| 1 | Row 13 | **(a) v2 only.** Lines 2, 5 (except the A0 exception), 7, 8, 9 and 10 drop; line 1 keeps stage 1 only and says P2.6 closes when v2 posts; no `NEW-ID` folder is created, so A0's registration and scripts, and line 13's `evidence/` folder, need a home (a dated A0 folder or R0's evidence; R0's registration and `claims.json` stay untouched either way). Line 4 loses its second notice. The notice carries no stage-2 registration. P-1 keeps the acceptance "v2 posted"; the calendar loses the stage-2 bars; rows 14, 18, 21 and 22 become moot. **(b) One replacement on 2027-03-08.** Line 1 drops stage 1's posting: the registrations still merge from 2026-12-21 after the 12-07 notice, and the paper posts once, after the 2027-02-22 notice. The design's third title option fits only this case. The cut-off rule needs a new fallback, because a late `NEW-ID` would leave P2.6 with no posting at all; the obvious one is to post the stage-1 text alone by 2027-03-29 [INFERENCE] |
| 1 | – | **An archival venue (TMLR) for v3.** Line 1's venue sentence names it; P3.1 then reuses none of v3's results, and P-9 says so more strongly |
| 2 | Row 14 | **(a) R0 addendum.** Line 2 is rewritten: the new claims go into `reports/r0-wang-zhang-2026/` under its post hoc label; `tests/test_bench_verdicts.py` needs its pinned ids extended; every "`NEW-ID`" in the other lines becomes "R0". **(b) R7.** `NEW-ID` is R7; P-8 renumbers P3.3 to R8 and R9 |
| 3 | Row 15 | **(a) Keep v1's title.** Line 3 says v1's title is kept and the abstract carries the reversal. The README and `CITATION.cff` titles do not change, and the paper-title correction in the R0 report stays as drafted |
| 4 | Row 16 | **(a) Seven days before each posting.** Line 4 shrinks to the protocol's rule: notices on 2026-12-28 for v2 and 2027-03-01 for v3. The registrations could then merge before the notice, as R0's verdicts were on `main` before its notice; line 1's merge date and Gate 3's order change with it. The objection clause can stay |
| 5 | Row 18 | **(b) Stage 2 as its own plan item after Phase 2.** Line 5 records only the A0 exception, P2.6 closes when v2 posts, and a new Phase 3 item carries `NEW-ID` and v3. April already holds P3.3's report on 2027-04-15, so that item needs its own month or its own waiver. P-1, P-5 and P-6 lose the March entries |
| 5 | – | **Read A0 as "evidence, not a report".** The exception sentence and its reason drop from line 5; P-6 loses its last clause |
| 6 | – | No options: the owner enters the facts. If the owner prefers not to record them, line 6 drops |
| 7 | – | **The protocol's table as written.** Line 7 drops. Single-run cells then take ✗ when no seed reaches v1's value and ✅ inside a 95% interval of the mean; a retraining change in v1's direction but larger than claimed gets no verdict; the registration must say how ◐'s "shrinks by more than half" is computed. Any change here after the notice restarts the 14 days for the registration |
| 8 | – | **F_8 for E8**, as the earlier design had it: E8's training levels then carry the window's own splits and dividends in both arms, E8-B is no longer a basis check, and E1-L regains the purpose of splitting an E1–E8 difference. **A dollar cap** needs new environment code. Either change after the notice restarts the 14 days |
| 8 | – | **Tolerance 1e-5.** Line 8 says 1e-5. It can change only before the registration merges |
| 9 | Row 21 | **(b) Review each default by 2026-12-06.** Line 9 lists the defaults as reviewed. A change to one that is a verdict rule, family or arm after the 12-07 notice restarts the 14 days. The design notes that 40 seeds for E1 would cost 23.21 CPU-h more and change only PPO's chance of a result |
| 10 | Row 22 | **(b) Change it before the stage-2 runs.** Line 10 says so; E3-0 no longer checks R0 setup B as it ran, so the bridge needs a new reference; W-2 is not applied and row 8 keeps its timing |
| 11 | Row 19 | **(b) Buy membership and market-cap data now.** Line 11 records the vendor, price and licence check (P0.6's pattern); a point-in-time test (E9) needs its own registration section and compute, and the data's arrival becomes a gate for stage 2. No vendor or price is recorded in the repository |
| 12 | Row 20 | **(a) Re-test in stage 2 (E5).** Line 12 says the LSTM claims are marked untested in v2 with a re-test registered, not withdrawn; E5's driver joins the code PRs, and its compute must be measured before the registration fixes its place in the queue |
| 13 | Row 17 | **(a) In full.** Line 13 says the notes are published under `reports/NEW-ID/`, after vendor prices and local paths are removed. **(c) Not at all.** Line 13 says cited numbers are checked against committed records and the papers' own text only |
| 14 | Row 23 | **(a) Keep v1's categories and licence.** Line 14 says so; the arXiv questions drop the cross-list ones |
| 15 | – | No options in the entry: [to be completed by the authors] |

## Edits elsewhere in `.plan/` and in `WHITEBOARD.md`

### P-1. `.plan/phase-2-live-verdicts.md`, the P2.6 row

Old:

```markdown
| P2.6 | arXiv v2 of Wang & Zhang 2609.31870 with the R0 findings; proposal in [paper-v2.md](paper-v2.md) | owner | P0.3 | v2 posted |
```

New:

```markdown
| P2.6 | arXiv v2 and v3 of Wang & Zhang 2609.31870 under one title ([paper-v2.md](paper-v2.md); [decisions](decisions.md), 2026-12-21). Stage 1, v2: corrections to v1, the R0 findings restated as post hoc evidence read by A0's registered rules, and a claim table; no runs. Stage 2, v3: report `NEW-ID`'s runs, registered before they start, on the laptop from 2027-01-16 to the 02-07 cut-off; second co-author notice 02-22 | owner | P0.3, P1.9 | v2 posted **2027-01-04** (fallback 01-11) after arXiv's written answer; `NEW-ID` published and v3 posted **2027-03-08** (latest 03-29). If `NEW-ID` is not published by 03-22, P2.6 closes on v2 and stage 2 becomes its own item |
```

### P-2. `.plan/phase-2-live-verdicts.md`, exit criteria

Old:

```markdown
## Exit criteria

- R2, R3, R4 published on schedule.
- Site live.
- At least two outside citations or write-ups of a report.
```

New:

```markdown
## Exit criteria

- R2, R3, R4 published on schedule.
- Site live.
- At least two outside citations or write-ups of a report.
- arXiv v2 posted; `NEW-ID` published and v3 posted, or P2.6 closed on v2 on 2027-03-22.
```

### P-3. `.plan/phase-1-first-reports.md`, a P1.9 row after P1.8

Old (the P1.8 row, which stays):

```markdown
| P1.8 | Issue templates: "Nominate a claim" (shipped in #87), "Submit a policy" | agent | – | Templates live; first nomination scored with the rubric |
```

New (P1.8 unchanged, then):

```markdown
| P1.8 | Issue templates: "Nominate a claim" (shipped in #87), "Submit a policy" | agent | – | Templates live; first nomination scored with the rubric |
| P1.9 | **P2.6 preparation** ([paper-v2.md](paper-v2.md)): owner decisions by 11-30 and 12-06; arXiv support questions in writing by 12-04; the stage-1 text with a claim-by-claim change list, A0's registration, `NEW-ID`'s registration with a `claims.json` of null verdicts, the corrections to R0 and the README, and the draft `decisions.md` entry; co-author notice **2026-12-07** with every draft, the evidence and the reproduction commands; on 12-21 three docs-only PRs in this order: the `decisions.md` entry, A0's registration, `NEW-ID`'s registration; A0's code, run and outputs 12-22 → 12-23, sent to the co-author as a supplement; code PRs and hashed downloads 12-22 → 2027-01-15. Fallback: notice 12-14, merges 12-28 | owner | P0.3 | Notice sent 12-07 with every draft; the three PRs merged in order from 12-21; A0's outputs on `main` and sent by 12-23 |
```

### P-4. `.plan/phase-1-first-reports.md`, exit criteria

Old:

```markdown
## Exit criteria

- R1 published on 2026-12-01 with the authors' reply or a dated "no reply".
- R2 draft with the authors.
- `pip install rl-pricing` works.
- Historical records are CI-computed.
```

New:

```markdown
## Exit criteria

- R1 published on 2026-12-01 with the authors' reply or a dated "no reply".
- R2 draft with the authors.
- `pip install rl-pricing` works.
- Historical records are CI-computed.
- P2.6's three docs-only PRs merged in order from 2026-12-21, and A0 run (P1.9).
```

### P-5. `.plan/README.md`, the calendar

Adds R5 and R6, which the calendar does not show, and a P2.6 section.

Old:

````markdown
```mermaid
gantt
  dateFormat YYYY-MM-DD
  axisFormat %b %d
  section Phase 0
  Lab scaffolding, R0 write-up          :p0a, 2026-10-15, 14d
  Decision ledger MVP                    :p0b, 2026-10-15, 12d
  Ledger fixes and canary                :p0c, 2026-10-19, 8d
  R3 first fill, target                  :milestone, 2026-10-23, 0d
  R3 start deadline                      :milestone, 2026-10-30, 0d
  First monthly live report              :milestone, 2026-11-02, 0d
  Launch                                 :milestone, 2026-11-02, 0d
  section Phase 1
  R1 FinRL ensemble                      :p1a, 2026-11-06, 25d
  R1 published                           :milestone, 2026-12-01, 0d
  R2 TradingAgents replication           :p1b, 2026-12-01, 35d
  section Phase 2
  R2 published                           :milestone, 2027-01-05, 0d
  R3 live window ends                    :milestone, 2027-01-29, 0d
  R3 published                           :milestone, 2027-02-15, 0d
  R4 published                           :milestone, 2027-03-15, 0d
  section Phase 3
  Lab paper and audit pilot              :p3, 2027-04-01, 90d
```
````

New:

````markdown
```mermaid
gantt
  dateFormat YYYY-MM-DD
  axisFormat %b %d
  section Phase 0
  Lab scaffolding, R0 write-up          :p0a, 2026-10-15, 14d
  Decision ledger MVP                    :p0b, 2026-10-15, 12d
  Ledger fixes and canary                :p0c, 2026-10-19, 8d
  R3 first fill, target                  :milestone, 2026-10-23, 0d
  R3 start deadline                      :milestone, 2026-10-30, 0d
  First monthly live report              :milestone, 2026-11-02, 0d
  Launch                                 :milestone, 2026-11-02, 0d
  section Phase 1
  R1 FinRL ensemble                      :p1a, 2026-11-06, 25d
  R1 published                           :milestone, 2026-12-01, 0d
  R2 TradingAgents replication           :p1b, 2026-12-01, 35d
  section Phase 2
  R2 published                           :milestone, 2027-01-05, 0d
  R5 published                           :milestone, 2027-01-26, 0d
  R3 live window ends                    :milestone, 2027-01-29, 0d
  R3 published                           :milestone, 2027-02-15, 0d
  R6 published                           :milestone, 2027-03-01, 0d
  R4 published                           :milestone, 2027-03-15, 0d
  section P2.6 arXiv v2 and v3
  Co-author notice period                :p26a, 2026-12-07, 14d
  A0 run                                 :p26b, 2026-12-22, 2d
  arXiv v2 posted                        :milestone, 2027-01-04, 0d
  NEW-ID runs to the cut-off             :p26c, 2027-01-16, 22d
  Second co-author notice                :p26d, 2027-02-22, 14d
  NEW-ID published and arXiv v3 posted   :milestone, 2027-03-08, 0d
  Stage 2 cut-off                        :milestone, 2027-03-22, 0d
  section Phase 3
  Lab paper and audit pilot              :p3, 2027-04-01, 90d
```
````

The bars end on the dates in `paper-v2.md`: the notice period on 12-21, A0 on
12-23, the runs on the 02-07 cut-off and the second notice on 03-08, as the
existing R1 bar ends on its 12-01 milestone.

### P-6. `.plan/README.md`, the "Maintainer time" risk

Old:

```markdown
| Maintainer time | One report per month maximum; nominations queue in issues |
```

New:

```markdown
| Maintainer time | One report per month maximum; nominations queue in issues. Waived for March 2027, which holds R6, `NEW-ID` and R4; A0's December 2026 work is an explicit exception ([decisions](decisions.md), 2026-12-21) |
```

### P-7. `.plan/README.md`, the file table

Old:

```markdown
| [`paper-v2.md`](paper-v2.md) | P2.6 proposal (2026-11-22): arXiv v2 and v3 of Wang & Zhang 2609.31870, gates, experiments, timeline |
```

New:

```markdown
| [`paper-v2.md`](paper-v2.md) | P2.6 plan (proposed 2026-11-22, decided 2026-12-21): arXiv v2 and v3 of Wang & Zhang 2609.31870, gates, experiments, timeline |
```

### P-8. `.plan/phase-3-authority.md`, P3.3

Old:

```markdown
| P3.3 | Reports R6 and R7 from scored nominations (R5 is FinRL-DeepSeek, see [`targets.md`](targets.md)) | agent | P1.8 | Published 2027-04-15 and 2027-05-15 |
```

New:

```markdown
| P3.3 | Reports R7 and R8 from scored nominations (R5 is FinRL-DeepSeek, see [`targets.md`](targets.md); R6 is the live LLM portfolio report, [`v2.md`](v2.md) M5) | agent | P1.8 | Published 2027-04-15 and 2027-05-15 |
```

If `NEW-ID` is named R7, write "R8 and R9" instead.

### P-9. `.plan/phase-3-authority.md`, P3.1 (optional)

Old:

```markdown
| P3.1 | Lab paper: "Do trading-AI results survive? Pre-registered reproductions of N published claims", covering R0–R4 plus the protocol. Venue: NeurIPS 2027 Datasets & Benchmarks or ICAIF 2027 (confirm deadlines in April) | agent drafts; owner and co-authors own it | R0–R4 | Submitted, and posted to arXiv |
```

New:

```markdown
| P3.1 | Lab paper: "Do trading-AI results survive? Pre-registered reproductions of N published claims", covering R0–R4 plus the protocol. Venue: NeurIPS 2027 Datasets & Benchmarks or ICAIF 2027 (confirm deadlines in April). It cites arXiv v3 of 2609.31870 and `NEW-ID` in one row and one paragraph and reprints none of their tables or figures ([`paper-v2.md`](paper-v2.md)) | agent drafts; owner and co-authors own it | R0–R4 | Submitted, and posted to arXiv |
```

### P-10. `.plan/paper-v2.md`, the status line and the whiteboard references

W-1 removes the rows that `paper-v2.md` cites by number, so each reference
changes with it, and the words that called the file a proposal change with
the status line. Line numbers are those of `3d3b390`.

Lines 3–10:

```markdown
Status: proposal of 2026-11-22. Nothing in it is decided. The open decisions
are rows 13 to 23 of [`WHITEBOARD.md`](../WHITEBOARD.md), each ending with its
recommended option. The owner's choices go into one
[`decisions.md`](decisions.md) entry, drafted by 2026-12-06 and merged on
2026-12-21, after the co-author notice period. That defers the rule of
[`README.md`](README.md), "change `decisions.md` first when direction
changes", by three weeks; the rows stay on the whiteboard until the entry
merges. Owner: Bicheng Wang.
```

becomes

```markdown
Status: proposed 2026-11-22; decided in the [`decisions.md`](decisions.md)
entry of 2026-12-21, merged after the co-author notice period, on the options
this file proposed. The new report's id is `NEW-ID`. Owner: Bicheng Wang.
```

Line 28:

```markdown
| v1's claims and the new runs on them | owns them; the new runs are the lab's record under a new report id | cites v3 and the new report in one row and one paragraph; reprints none of their tables or figures |
```

becomes

```markdown
| v1's claims and the new runs on them | owns them; the new runs are the lab's record under report `NEW-ID` | cites v3 and `NEW-ID` in one row and one paragraph; reprints none of their tables or figures |
```

Line 34:

```markdown
| A point-in-time universe on licensed data | named as open (row 19) | if data are bought |
```

becomes

```markdown
| A point-in-time universe on licensed data | named as open | if data are bought |
```

Line 38:

```markdown
does not reuse its results. Proposed: v2 and v3 stay on arXiv only, and the
```

becomes

```markdown
does not reuse its results. Decided: v2 and v3 stay on arXiv only, and the
```

Line 81:

```markdown
A research round prepared this proposal. It made a claim-by-claim inventory of
```

becomes

```markdown
A research round prepared the proposal. It made a claim-by-claim inventory of
```

Lines 88–90:

```markdown
and nothing in the repository was changed. The notes, the draft registrations
and the draft corrections are kept outside the repository until the co-author
notice period ends.
```

becomes

```markdown
and nothing in the repository was changed. The drafts were published under
`docs/paper/` on 2026-11-29. The notes are not published as a set; what v2, v3
and `NEW-ID` cite is committed with its sources in `reports/NEW-ID/evidence/`.
```

Line 92:

```markdown
## Proposed shape: two replacements under one title
```

becomes

```markdown
## Shape: two replacements under one title
```

Line 94:

```markdown
Title proposed for both (row 15): *Deep Reinforcement Learning for Equity
```

becomes

```markdown
Title of both: *Deep Reinforcement Learning for Equity
```

Line 132:

```markdown
   2026-12-21, 14 days later, twice the protocol's seven (row 16): a pull
```

becomes

```markdown
   2026-12-21, 14 days later, twice the protocol's seven: a pull
```

Line 139:

```markdown
   the cross-lists (row 23) go to arXiv support in writing by 2026-12-04.
```

becomes

```markdown
   the cross-lists go to arXiv support in writing by 2026-12-04.
```

Line 190:

```markdown
**Totals**, from the unrounded per-item figures. The proposed core (E3-0, E1,
```

becomes

```markdown
**Totals**, from the unrounded per-item figures. The registered core (E3-0, E1,
```

Line 201:

```markdown
E2 run in parallel. At the cut-off proposed for the registration, 2027-02-07,
```

becomes

```markdown
E2 run in parallel. At the registered cut-off, 2027-02-07,
```

Line 203:

```markdown
planned run or the cut-off. Not proposed for v2 or v3: E3-B (a one-switch
```

becomes

```markdown
planned run or the cut-off. Not in v2 or v3: E3-B (a one-switch
```

Line 208:

```markdown
point-in-time universe) wait on rows 20 and 19.
```

becomes

```markdown
point-in-time universe) are not run in v2 or v3
([`decisions.md`](decisions.md), 2026-12-21).
```

Line 231:

```markdown
All dates are proposals.
```

becomes

```markdown
Dates as decided on 2026-12-21 ([`decisions.md`](decisions.md));
`reports/NEW-ID/preregistration.md` registers the stage-2 run dates and cut-offs.
```

Line 235:

```markdown
| 2026-11-23 → 11-30 | Owner reads the design in the private notes, decides rows 13 to 16 and, under row 14, names the new report's id; no v2 work in the repository | R1 draft to its authors (P1.1), the R2 decisions (Phase 1 owner decision 2) and R5's L1 go/no-go (R5 pre-registration §14) on 11-24; R1 published and the R2 pre-registration due 12-01 |
```

becomes

```markdown
| 2026-11-23 → 11-30 | Owner reads the design in the private notes, decides the scope, the report id (`NEW-ID`), the title and the notice | R1 draft to its authors (P1.1), the R2 decisions (Phase 1 owner decision 2) and R5's L1 go/no-go (R5 pre-registration §14) were set for 11-24; R1 published and the R2 pre-registration due 12-01 |
```

Line 236:

```markdown
| 12-02 → 12-06 | Rows 17 to 23 decided, row 23 before the arXiv support questions go out in writing by 12-04; A0's registration, the stage-1 draft with its change list, the stage-2 registration draft, the 26 corrections, the draft `decisions.md` entry, and the evidence and reproduction commands for the notice. By 12-04 the owner confirms the 12-07 notice or moves to the fallback | drafts on unpushed local branches |
```

becomes

```markdown
| 12-02 → 12-06 | The other P2.6 decisions taken, the arXiv metadata before the arXiv support questions go out in writing by 12-04; A0's registration, the stage-1 draft with its change list, the stage-2 registration draft, the 26 corrections, the draft `decisions.md` entry, and the evidence and reproduction commands for the notice. By 12-04 the owner confirms the 12-07 notice or moves to the fallback | the drafts stay drafts until they merge under the report's id |
```

Line 248:

```markdown
| **03-08 (Mon)** | **Publish the new report; post stage 2 (arXiv v3)** | R4 draft to its authors the same day, published 03-15 (P2.3); needs the March waiver (row 18) |
```

becomes

```markdown
| **03-08 (Mon)** | **Publish the new report; post stage 2 (arXiv v3)** | R4 draft to its authors the same day, published 03-15 (P2.3); under the March waiver |
```

Line 262:

```markdown
exception are in row 18. Stage 1 is a paper version, not a report. The first
```

becomes

```markdown
exception are in [`decisions.md`](decisions.md). Stage 1 is a paper version, not a report. The first
```

### W-1. `WHITEBOARD.md`, remove the P2.6 section

Delete the section, from its heading to the blank line before "Smaller
notes". The rows of the other sections keep their numbers.

Old:

```markdown
## arXiv v2 of the paper (P2.6)

Planning choices, not code findings: these come from the P2.6 proposal of
2026-11-22 ([`.plan/paper-v2.md`](.plan/paper-v2.md)). Rows 13 to 16 are
needed by 2026-11-30, row 23 by 2026-12-04, when the arXiv questions go out,
and the others by 2026-12-06, the end of the drafting week. Each Options cell
ends with its recommendation.

| # | Question | What was found | Options |
| --- | --- | --- | --- |
| 13 | **Scope and staging of P2.6.** v2 on existing evidence only, or add registered runs? | P2.6 reads "arXiv v2 of Wang & Zhang 2609.31870 with the R0 findings" (owner; depends on P0.3). R0 ran no L1 and lists rolling retraining, leveraged LSTM, cumulative return, alpha and beta against the index, and four agents' return and drawdown figures as not tested (its Deviations 2, 3 and 8). A restatement needs no runs; new runs need a registration merged before their code (`.plan/lab-protocol.md`) | (a) v2 only, on existing evidence (stage 1 of `.plan/paper-v2.md`), as the plan words P2.6; (b) one replacement on 2027-03-08, after registered runs; (c) two replacements under one title: v2 on existing evidence on 2027-01-04, v3 after the registered runs, with its timing in row 18. (b) and (c) change P2.6's scope and need a `decisions.md` entry. Recommended: (c) |
| 14 | **Vehicle for the new runs.** An R0 addendum, R7, or a new report id? | R0 is published under a post hoc pre-registration; an addendum would add claims to it, and their verdicts could not shed that label. `tests/test_bench_verdicts.py` (`test_r0_is_in_the_generated_readme`) pins R0's eight claim ids. P3.3 plans "Reports R6 and R7 from scored nominations" (`.plan/phase-3-authority.md`), but R6 is already the live LLM portfolio report (`README.md`), so P3.3 needs renumbering in any case, and "R7" would collide with its second report | (a) R0 addendum; (b) R7, with P3.3 renumbered; (c) a new id named by the owner, with its own registration, `claims.json` and `reply.md`, R0's files untouched. Recommended: (c) |
| 15 | **Title.** Keep v1's title, or change it at v2? | v1's title (`CITATION.cff`, `references`) names forward retraining, which R0 did not test (Deviation 8). The bare arXiv identifier resolves to the latest version. A title held for v2 and v3 must stay true if v3 never posts | (a) keep v1's title and carry the changes in the abstract; (b) *Deep Reinforcement Learning for Equity Trading: Corrections and a Multi-Seed Re-Examination*, held for v2 and v3: it keeps v1's opening words and names no method that v2 does not test. Recommended: (b) |
| 16 | **Co-author notice for v2.** Which date, and how long? | The protocol gives every author, co-authors of the lab's own work included, seven days before publication (`.plan/lab-protocol.md`, Authors); neither it nor `decisions.md` mentions a revision of the lab's own paper. `reports/r0-wang-zhang-2026/reply.md` records the R0 notice as sent on 2026-11-01 23:19 UTC, the announcement about seven hours later as a deviation from the seven-day rule, and no reply yet | (a) seven days before each posting; (b) one notice on 2026-12-07 carrying every v2 draft (stage-1 text, both registrations, the R0 and README corrections, the draft `decisions.md` entry) with the evidence and the reproduction commands, none of them merged, pushed or opened as a pull request before 2026-12-21, and a second 14-day notice from 2027-02-22 for the new report and v3. Recommended: (b) |
| 17 | **The research round's notes and drafts.** Publish them in the repository once the notice period ends? | The research round's notes, draft registrations and draft corrections are kept outside the repository until the notice period ends. The registrations and corrections are planned to merge from 2026-12-21; nothing is planned for the notes themselves. `decisions.md` (2026-10-12): "Publish every result, including negative ones" | (a) in full, under the new report's folder; (b) in part: what v2, v3 and the new report cite, with its sources, in the new report's `evidence/`; (c) not at all. Recommended: (b), so that every cited number can be checked from the repository |
| 18 | **Calendar.** Stage 2 inside P2.6, or as its own later item? | `.plan/README.md` caps reports at one a month (Risks, "Maintainer time"). January holds R2 (01-05) and R5 (01-26), February R3 (02-15), March R6 (03-01) and R4 (03-15) (`README.md`, `.plan/phase-2-live-verdicts.md`; the `.plan/README.md` calendar shows neither R5 nor R6). R5 L2 holds the laptop until 2027-01-15. Stage 1 needs no runs; its analysis-only registration (A0) would run in December. P2.6's window ends 2027-03-31, and P3.3 schedules a report on 2027-04-15 | (a) stage 2 inside P2.6: the new report and v3 on 2027-03-08 under a one-month waiver of the cap, with A0's December run as an explicit exception, both in one `decisions.md` entry; if the report is not published by 2027-03-22, P2.6 closes on stage 1; (b) stage 2 as its own plan item after Phase 2. Recommended: (a) |
| 19 | **Point-in-time universe.** Defer it, or buy data now? | No source in the repository or its data plan supplies historical index membership or market capitalisation. P0.6 (Sharadar Prices) covers prices only, and no written confirmation or purchase is recorded. R0 kept the 2021 list and calls it survivorship-biased by construction | (a) defer it to P3.1 or a later version, and state it as open in v2 and v3; (b) buy membership and market-cap data now; no vendor or price is recorded in the repository. Recommended: (a) |
| 20 | **Forecast (LSTM) strategy.** Re-test it under the lab's engine? | R0's two LSTM verdicts are ? inconclusive, because the LSTM it could run is not the paper's pipeline (its Deviation 5); leveraged LSTM was not tested (Deviation 8). A re-test (E5) needs new driver code, and its compute has not been measured | (a) re-test it in stage 2 (E5); (b) do not re-test it in v2 or v3, and say so; how v2 reports those claims is in the private notes. Recommended: (b) |
| 21 | **Technical defaults of the stage-2 registration.** Accept them as a bundle? | The design sets these defaults: 20 seeds for E1, E1-H and E8 (E8 in two blocks of 10, with a 10-seed fallback), 10 for E8-B, E1-S's training arm, E1-L, E8-H and E8-D, and 5 for E11; yearly retraining slices, with holdings carried across each boundary; the share environment without the turbulence rule, with `terminated=True` (row 22); deterministic evaluation, with sampled actions as a zero-fit replay for the three stochastic policies (A2C, PPO, SAC); 1/N as the primary baseline, and SPY total return for alpha and beta; a risk-free rate of 0, and T-bill excess returns as well for E8; every L2 run on the laptop, and E2 attempted on GitHub Actions. The hyperparameters and price basis of each experiment, the verdict rules and the predictions are set out in the private notes. A change during the notice period to a verdict rule, family or arm restarts the 14 days | (a) accept these defaults as a bundle; (b) review each in the registration draft, by 2026-12-06. Recommended: (a) |
| 22 | **End-of-data handling during the stage-2 runs** (row 8). Freeze `terminated=True` for every stage-2 run? | Row 8 suggests changing it after R1's runs, as a declared deviation. The stage-2 runs (2027-01-16 → 02-07) would then fall after the change. Their bridge run (E3-0) checks R0 setup B, which ran with `terminated=True`, so a change between the bridge and E1 would break it | (a) freeze `terminated=True` for every stage-2 run, declare it, and change it afterwards as its own step, which replaces row 8's suggested timing; (b) change it before the stage-2 runs, so that E3-0 no longer checks R0 as it ran. Recommended: (a) |
| 23 | **arXiv metadata at v2.** Change the cross-lists and the licence? | v1's primary category is cs.LG, cross-listed to cs.AI, cs.CE and cs.MA. arXiv's help pages do not say whether a replacement can drop a cross-list or whether a q-fin cross-list needs an endorsement; that question goes to arXiv support by 2026-12-04. Each version carries its own licence | (a) keep v1's categories and licence; (b) keep cs.LG, add q-fin.TR, ask to drop cs.MA, and give v2 CC BY 4.0. Recommended: (b) |

```

New: nothing.

### W-2. `WHITEBOARD.md`, row 8

Row 8 stays open; only its timing is settled. Row 22's option (a) replaces
row 8's "until R1's runs are done", so the new text names both waits instead
of adding a second, conflicting one.

Old:

```markdown
| 8 | Share-trading env: end of data as a time limit, not a terminal state? | `rl/env/env_stocktrading.py` returns `terminated=True` at the end of the data, so SB3 does not bootstrap there; `rl/bench/gym_env.py` returns `truncated=True`. Changing it would change R0 setups A and B and R1 L2/L3 numbers. Suggested: leave it until R1's runs are done, then change it as a declared deviation |
```

New:

```markdown
| 8 | Share-trading env: end of data as a time limit, not a terminal state? | `rl/env/env_stocktrading.py` returns `terminated=True` at the end of the data, so SB3 does not bootstrap there; `rl/bench/gym_env.py` returns `truncated=True`. Changing it would change R0 setups A and B and R1 L2/L3 numbers. Suggested: leave it until R1's runs and `NEW-ID`'s runs, which end on 2027-02-07, are done, then change it as a declared deviation, as its own step ([`.plan/decisions.md`](.plan/decisions.md), 2026-12-21) |
```

## Sources

Not part of the pull request. "Private notes" are the private notes, which
are not in the repository. Repository paths are at `3d3b390` unless a commit
is named. A "Reopen if" cell without a row below is a proposal for the owner
[INFERENCE].

| Line | Fact or number | Source |
| --- | --- | --- |
| 1 | Stage contents; v2 on 2027-01-04 (fallback 01-11); v3 on 2027-03-08 (latest 03-29); E4; E2 "if its container works"; "stand alone as the final version"; "registered before the runs", E8-P excepted | `.plan/paper-v2.md`, "Proposed shape", "Cut-off", "Wording"; private notes |
| 1 | arXiv only; venue before 2027-04-01; one home per result set | `.plan/paper-v2.md`, first section; private notes |
| 1 | Deferral of "change `decisions.md` first" by three weeks | `.plan/paper-v2.md`, status line |
| 1 | Reopen if the co-author asks for one replacement, or arXiv's answer makes a second one harder | private notes |
| 1 | 55.5% marked ✗; Deviation 8; laptop held until 2027-01-15; "about nine more weeks" | `.plan/paper-v2.md`, "What exists today" and "Why two rather than one" |
| 2 | Addendum label; eight pinned claim ids; R6 already used; collision | `WHITEBOARD.md` row 14; `README.md:61` |
| 2 | A0 files under the new report; R0's `preregistration.md` and `claims.json` not edited; superseded-claim notes and one pointer line | `.plan/paper-v2.md`, "Code and data to prepare", Gate 4; private notes |
| 2 | R7 and R8 for P3.3 [INFERENCE] | from `WHITEBOARD.md` row 14 and `.plan/phase-3-authority.md:10` |
| 3 | Title and its reasons | `WHITEBOARD.md` row 15; `.plan/paper-v2.md`, "Proposed shape"; private notes |
| 4 | 2026-12-07; 14 days; 2026-12-21; 2027-02-22; contents of the notice; restart rule | `WHITEBOARD.md` row 16; `.plan/paper-v2.md`, Gate 1 |
| 4 | Objection procedure; A0 supplement on 2026-12-23 | private notes |
| 4 | Protocol's seven days; R0 notice 2026-11-01 23:19 UTC, about seven hours, no reply recorded; merge within a minute | `.plan/lab-protocol.md`, Authors; `WHITEBOARD.md` row 16; `.plan/paper-v2.md`, "What exists today" and Gate 1 |
| 5 | Waiver; exception; 2027-01-16, 02-01, 02-07, 02-22, 03-08, 03-22, 03-29 | `WHITEBOARD.md` row 18; `.plan/paper-v2.md`, Timeline; private notes |
| 5 | R2 01-05, R5 01-26, R6 03-01, R4 03-15; cap exceeded without P2.6 | `WHITEBOARD.md` row 18; `README.md:60–61`; `reports/r5-finrl-deepseek/preregistration.md:800`; private notes |
| 5 | R1 2026-12-01 and R4 gate 2026-12-15 in A0's month; maintainer time; "evidence, not a report" | `.plan/README.md:184`; private notes |
| 5 | "the registered cut-offs apply, and no date moves" [INFERENCE] | from `.plan/paper-v2.md`, Risks, laptop row |
| 6 | The authorship facts; responsibility note; "we" | private notes |
| 7 | The rules for level cells, signed claims, TD3, the composite claim, metrics, the untrained-network control | private notes |
| 7 | ±1.49 pp; ±2.14 log points a year; 1/(n + 1); 89% against 50% | private notes |
| 7 | ✗, ◐ ("exceeds") and ? for signed claims; beta's two-sided ✗ | private notes |
| 7 | The protocol's table gives no verdict for a larger change than claimed and does not define how "shrinks by more than half" is measured [INFERENCE: a reading of the table] | `.plan/lab-protocol.md`, Verdicts |
| 8 | F_21 and F_8L construction; 1.324 and 2022-04-11; 2000-01-01 to 2026-01-01; `848a611`; 1e-6; stop without substitution | private notes |
| 8 | AMZN 20 times after 2022-06-06; NVDA 4 times after 2021-07-20 and 40 times after 2024-06-10; "conditional on the cap regime of F_8L" | private notes |
| 8 | Levels in the state; cap in shares; chosen on information timing | private notes |
| 9 | Seeds; slices; environment; evaluation; baselines; risk-free rate; platform | `WHITEBOARD.md` row 21 |
| 9 | 894 fits, 97.27 CPU-h, 68.25 CPU-h; 392 fits, 53.46 CPU-h | `.plan/paper-v2.md`, "Totals" |
| 9 | Addendum rule | `.plan/paper-v2.md`, Gate 3 |
| 9 | What 20 seeds resolve | private notes |
| 10 | Freeze; bridge on setup B; row 8's timing | `WHITEBOARD.md` rows 8, 22 |
| 10 | 2027-02-07 as the end of the runs | `.plan/paper-v2.md`, Timeline |
| 11 | No membership or market-cap source; P0.6 prices only; survivorship-biased by construction | `WHITEBOARD.md` row 19 |
| 11 | Rectangular panel; "post-selection, not researcher-blind" | private notes |
| 12 | R0's LSTM verdicts; Deviations 5 and 8; E5 compute | `WHITEBOARD.md` row 20; `.plan/paper-v2.md`, "What exists today" |
| 12 | SPY alone, no fees, leverage 1 and 2; 20 stocks at 0.1%; comparative claims withdrawn; rows relabelled | private notes |
| 13 | Option (b); "Publish every result, including negative ones" | `WHITEBOARD.md` row 17; `.plan/decisions.md:28` |
| 13 | No vendor prices | `.plan/lab-protocol.md`, Data and licences |
| 14 | v1's categories; help pages; licence per version | `WHITEBOARD.md` row 23 |
| 14 | q-fin.TR; drop cs.MA; CC BY 4.0 | private notes |
| P-5 | R5 2027-01-26; R6 2027-03-01; the calendar shows neither | `README.md:60–61`; `WHITEBOARD.md` row 18 |
| P-8 | P3.3's "R6 and R7"; R6 in use | `.plan/phase-3-authority.md:10`; `README.md:61`; `.plan/v2.md:27` |
| W-2 | Row 22's option (a) replaces row 8's timing; R1's runs and `NEW-ID`'s runs both precede the change | `WHITEBOARD.md` rows 8 and 22; `.plan/paper-v2.md`, Timeline (cut-off 2027-02-07) |
| 4 | The R0 notice and the announcement about seven hours later | `reports/r0-wang-zhang-2026/reply.md`, "Notice status" |

## Placeholders

| Placeholder | Where | What fills it |
| --- | --- | --- |
| `NEW-ID` | everywhere | the new report's id, named by the owner (row 14) |
| `[OWNER:date-13-16]` | line 1 | date the owner decided scope, report id, title and notice (planned by 2026-11-30) |
| `[OWNER:date-17-23]` | line 1 | date the owner decided the other lines (planned by 2026-12-06) |
| `[to be completed by the authors]` | lines 6 and 15 | the authorship facts (line 6); the public statements about v1 (line 15) |
| `[OWNER:arxiv-sent]` | line 14 | date and channel of the written questions to arXiv support (planned by 2026-12-04) |

No value in this file needs A0 or a run.
