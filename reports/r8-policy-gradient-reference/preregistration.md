# R8 pre-registration: sampled and computed policy gradients in portfolio backtests

> **DRAFT FOR COMMENTS. Not registered.** It has been on `main` since 2026-12-24 so
> that it can be read and changed there. Comments go on
> [#186](https://github.com/BichengWang/RL-pricing/issues/186). It becomes the
> registration when a later pull request removes this note, which is what "the
> merge" means in this file. That is not before 2027-01-08, and not before the
> industry data (§5.2) and the cap of 30 CPU-hours (§11) are approved on the same
> ticket. Until then no code of the study is committed and no study run starts.
> After it, changes are dated addenda.

Authors: Bicheng Wang and Yue Wu.

The plan is [`new-rl-algorithms.md`](../../.plan/new-rl-algorithms.md). The paper
is drafted in
[financial-agent](https://github.com/BichengWang/financial-agent/tree/main/docs/paper)
and defines the symbols. Where they differ from this file, this file holds; §12
lists the differences.

**Reference code.** Where this file leaves a detail open, the planning code in
[`prereg-observations/`](prereg-observations/README.md) is the definition:

| Subject | Code |
| --- | --- |
| Account, policy, planted markets | `lib.py` |
| Training of every arm | `runs.py`, function `fit` (`pooled` there is `independent` here, `mlp` is *flat*) |
| Noise and formulas of Q1 | `theory/planted_noise.py`, `theory/check_networks.py` |
| Sharpe test | R7's [`market_a0.py`](../r7-wang-zhang-retest/evidence/a0/market_a0.py), function `studentised_cbb` |

## 1. Questions

A daily backtest that replays recorded prices lets us compute the policy
gradient that RL algorithms estimate from sampled actions. With the computed
gradient as the reference:

- **Q1.** How noisy is each learning signal, and do the paper's formulas give
  that noise?
- **Q2.** How far is each arm from the computed gradient on its own training
  sessions, and does noise order the arms?
- **Q3.** Which arms find a signal that is known to exist?
- **Q4.** Which arms do better on 63.8 years of real industry returns?

GRPO against PPO is the headline contrast. All four questions run, and all four
answers are published, whatever the first ones show.

## 2. What had been seen before this was written

- **Two planning passes** on 2026-12-22 and 23, on training sessions of
  `us-sectors` and `us-multi-asset` and on planted markets. The first covered three
  learning rates (3e-4, 1e-3, 3e-3), both networks, histories of 4,025 to 64,000
  sessions, and policies taken at the end and picked by validation; not every
  combination ran. A review found flaws in it. The corrected pass used one learning
  rate, seeds 0 to 2 and the last policy. The paper draft reports the corrected
  pass, and both are published with this file.
- **They shaped this design.** The contrasts, the order rule of §8.2 and its bar,
  the margins and the number of seeds were chosen with these results in hand. The
  answers to Q1 on two panels were known, and so was the direction of most
  contrasts at three seeds.
- **Industry returns before 1963** were used to choose the block of the Sharpe test
  among the automatic length and 1, 5, 21, 63 and 126 sessions (§8.4), to check the
  engine's timing and to time six fits, whose results were neither printed nor
  stored.
- **Industry returns from 1963 on** entered no statistic. Their dates were counted
  and the file was checked for gaps.
- **Test windows of the ranked tasks:** no arm of this study was scored there. But
  45 learned entries of other methods were, so these panels are secondary.

## 3. The published claim this bears on

FRPO ([arXiv:2611.07750](https://arxiv.org/abs/2611.07750), v1, §4.4, Table 4),
quoted:

> "Table 4 shows that same-path grouping increases mean CR from 46.45% to 56.06%,
> with higher AR and Sharpe and lower MDD."

Their setting is the DJIA 30 with ten paired seeds and two parts of their method
switched off. Contrast 2 (§8.3) asks whether the same direction appears here. It
is an analogue and not a replication: our arms scale advantages over the batch
where theirs scale within the group, and the policy head, the features and the
data differ. We give no verdict on their claim or on its size.

## 4. Arms

A batch has *B* = 16 windows of *H* = 21 sessions. Write *r*ᵢₜ for the log growth of
the account in session *t* of window *i*, times 100; *R*ᵢ for its sum over the
window; and *U*ᵢₜ for its sum from *t* to the end. SD is the sample standard
deviation (*n* − 1) over the 16 × 21 entries.

| Arm | Windows | Advantage of window *i*, session *t* | Then divided by |
| --- | --- | --- | --- |
| `ppo` | 16 | δᵢₜ + 0.95 × the advantage of *t* + 1, with δᵢₜ = *r*ᵢₜ + *V*ᵢ,ₜ₊₁ − *V*ᵢₜ and *V* = 0 after the last session; then centred over the batch | SD + 1e-8 |
| `independent` | 16 | *R*ᵢ minus the batch mean | SD + 1e-12 |
| `rloo` | 2 × 8 copies | *R*ᵢ minus the mean of the other seven copies | SD + 1e-12 |
| `grpo` | 2 × 8 copies | *R*ᵢ minus the mean of the eight | their population SD + 1e-8 |
| `gspo` | 2 × 8 copies | as `grpo` | as `grpo` |
| `rtg` | 2 × 8 copies | *U*ᵢₜ minus the mean of the other seven *U*ⱼₜ | SD + 1e-12 |
| `path`, `path-mean` | 16 | none | – |

- **Sampled arms** (the first six) take four full-batch Adam steps on each batch.
  The loss is minus the mean over all entries of min(ρA, clip(ρ, 1 − ε, 1 + ε)A),
  with ρ the density ratio to the policy that drew the batch. Observations, actions
  and advantages stay fixed over the four steps. `gspo` has one ratio a window, the
  geometric mean of its daily ratios, and averages over windows.
- **The critic of `ppo`** is a separate flat network. After each policy step it
  takes one Adam step at the same learning rate on the squared distance to the raw
  advantage plus the old value.
- **Computed arms** take one step on minus the mean of *R*ᵢ, back-propagated through
  the whole window, the holdings and later observations included. `path` samples its
  weights; `path-mean` uses the policy's mean weights.
- **All arms:** 595 batches, 199,920 environment steps; Adam with betas 0.9 and
  0.999 and epsilon 1e-8, no schedule; policy gradient norm clipped at 0.5;
  windows drawn uniformly with replacement; every window starts in cash; float64.
  Arms of one seed start from the same weights.
- **Account.** `rl.bench`: a fee of 5 bp on the traded notional, long only, cash
  earns nothing.
- **Policy.** Dirichlet over the assets and cash with parameters softplus(network),
  clipped to [0.05, 100]. It sees the 11 features of `rl.bench.features` for each
  asset, the holdings and cash. It is scored at its mean.
- **Networks.** *Flat*: two hidden layers of 64 tanh units on everything at once.
  *Shared*: one such network applied to each asset (its features, their
  cross-sectional means, its weight, cash), and one for cash.
- **Placebo:** `grpo` with the eight advantages of each group shuffled once a batch.
- **Not an arm:** groups of actions drawn at one state and scored on the next day
  alone, as in the code of [2505.06408](https://arxiv.org/abs/2505.06408). They learn
  a different target, because they ignore that today's weights set tomorrow's fees.
  Every arm here learns from the growth of the whole window.
- **References, not arms.** 1/N: equal weights in the risky assets, bought once and
  left to drift. On planted markets also the rule that knows the signal, tuned for
  each strength on a market with seed 7000 as in `runs.py`, and the shipped `ppo`
  entrant (Stable-Baselines3). On the slow market the rule uses that market's own
  signal and is tuned the same way. On real panels also 1/N rebalanced monthly and
  minimum variance, with the leaderboard's settings.

**Random streams** of study seed *s*: policy weights from torch seed *s*, critic
weights 10,000 + *s*, action draws 20,000 + *s*, windows from numpy seed *s*,
placebo shuffles from numpy seed 30,000 + *s*. Scoring draws nothing. Every fit
sets its own streams, so the order and number of processes do not matter.

## 5. Panels

### 5.1 Planted markets

Take the daily log returns of the nine `us-sectors` funds to 2014-12-31 and
subtract each fund's mean. Draw days in blocks (stationary bootstrap, mean length
20), keep each day's nine returns together, and multiply each day by a random
sign. Then add `ic` · σᵢ · zᵢₜ to fund *i* on day *t*:

- σᵢ is the standard deviation over days of fund *i*'s demeaned return minus the
  day's average over funds;
- zᵢₜ is minus the cross-sectional z-score (population SD) of the last five
  sessions' log price change **in the generated market**, earlier signals
  included, and zero for the first five days.

`ic` is 0 (*none*), 0.05 (*medium*) or 0.10 (*strong*). The *slow* signal is plus
the z-score of the last 63 sessions, with `ic` 0.10. The open equals the previous
close.

| Panel | Market seed | Sessions | Scored stretches of 400 |
| --- | --- | ---: | ---: |
| Training | 10,000 + *s* | 4,025 or 26,000 | 9 or 64 |
| Validation | 30,000 + *s* | 1,456 | 3 |
| Test | 50,000 + *s* | 20,000 | 49 |

The features use the first 200 sessions. After them a policy is scored in
consecutive stretches of 400 sessions, each starting in cash; the rest is dropped.
Planning used market seeds 1000 to 1002, 5000 to 5002 and 7000.

### 5.2 Twelve US industries

Kenneth R. French Data Library, *12 Industry Portfolios, Daily*, value-weighted,
October 2026 CRSP database: 26,360 sessions from 1926-07-01 to 2026-10-30, none
missing. Hash in §13.

- **Prices.** The close is the cumulated return. Open, high and low equal it, and
  volume is constant.
- **Timing.** A decision at the close of *t* is filled at the close of *t* + 1 and
  first earns the return of *t* + 2. Checked in the engine
  (`checks/industry_panel.py`).
- **Test.** 1963-01-02 to 2026-10-30, 16,065 sessions, in 13 blocks that start in
  1963, 1968, …, 2023. The last block ends with the file.
- **Refits.** For a block that starts in year *Y*, an arm is trained from the
  starting weights of its seed on 1926-07-01 to the end of year *Y* − 4. The years
  *Y* − 3 to *Y* − 1 pick the checkpoint.
- **Account.** One an arm and seed, in cash at the last close of 1962 and never
  reset. A new policy decides for the first time at the close before its block and
  is filled at the block's first close; until then the old holdings stay.
- **1/N** trades to equal weights at the first fill of every block, pays the fee on
  that trade and drifts in between.
- All 16,065 close-to-close returns count, entry fees included.

Nobody can buy these series at these prices, and stale prices in the early decades
can look like predictability. §10 has the checks.

### 5.3 Ranked tasks

`us-sectors`, `us-multi-asset` and `paper-2021`, with the windows, fills and fees of
the benchmark, the industry settings of §6 and seeds 100 to 104. Descriptive: no
test and no verdict.

## 6. Tuning and checkpoints

- **Grid.** Nine configurations an arm: learning rate 3e-4, 1e-3 or 3e-3, times
  clip range ε 0.1, 0.2 or 0.4 for the sampled arms, or times weight decay 0, 1e-4
  or 1e-2 (AdamW) for the computed arms.
- **Checkpoints.** After batches ⌈595*j*/20⌉ for *j* = 1 to 20. The one with the
  best validation score is used, the earlier one on a tie. The score is growth over
  1/N on planted markets, and the Sharpe ratio of one account over the validation
  years, started in cash, on real panels.
- **Planted markets.** For each arm and network: strong signal, 4,025 sessions,
  seeds 200 to 204, highest mean growth over 1/N on the seeds' test markets. The
  choice is used in every planted cell.
- **Industries.** For each arm and network: trained to 1954-12-31, checkpoint picked
  on 1955 to 1957, seeds 200 to 204, highest mean Sharpe ratio on 1958 to 1962. The
  network with the higher mean over its eight chosen arms and five seeds is used
  for every arm in Q4 and on the ranked tasks.
- **Ties** go to the smaller learning rate, then the smaller second value, then the
  flat network.
- The placebo uses `grpo`'s configuration, and runs with ten times the samples use
  their arm's. Nothing is tuned after 1962 or on a study seed.

## 7. Measures

- **Growth over 1/N**, points a year: 100 × 252 × (mean daily log growth of the
  policy minus that of 1/N) over the scored stretches.
- **Sharpe ratio:** √252 × mean ÷ SD of daily simple returns after fees, no
  risk-free rate. In Q4 the series of an arm is the average of its ten seeds' daily
  returns, an index that rebalances between seeds at no cost. The Sharpe ratio of
  every seed is printed beside it.
- **Noise of an estimator** at a fixed policy: its mean squared error for a batch
  of 16 windows, before clipping and before advantages are scaled. It is the mean
  over 1,000 batches of (ĝ − g₁)·(ĝ − g₂), where g₁ and g₂ are two separate averages
  of the computed gradient over every training window with eight action draws each.
  `independent` is measured in its unbiased form, 16/15 times the covariance with
  the batch mean; training rescales it anyway. For `ppo` a critic is first fitted to
  the policy being measured, as in the planning code. Tables print the noise
  relative to that of `path`. With *s* = 300, g₁ and g₂ use
  torch seeds 40,000 + *s* and 50,000 + *s*, and the batches of every estimator start
  from torch and numpy seeds 60,000 + *s*.

## 8. Tests and decision rules

Error is controlled at 5% within each of three families by Holm's method: the ten
contrasts of Q3, the five of Q4, and the eight comparisons with 1/N in Q4. It is
not controlled across them. Intervals are 95% and unadjusted. The contrasts of a
question are computed once, when all its fits are done.

**Words for a contrast:**

- *different*: Holm-adjusted p below 0.05;
- *small*: the interval lies inside ±3 points a year (Q3) or ±0.15 (Q4);
- both can hold, and then both are said;
- *inconclusive*: neither. Failing to find a difference is never reported as
  equality.

### 8.1 Q1: noise

Cells: the training sessions of `us-sectors`, `us-multi-asset` and the industries
to 1954, and one planted market each with no and with a strong signal (4,025
sessions); times three policies (the start, after `rtg`, after `path`); times flat
with *H* = 21, flat with *H* = 63 and shared with *H* = 21. That makes 45. The
policies have seed 300, learning rate 1e-3, ε 0.2, no weight decay, and are taken
after the last batch.

1. **Formulas.** With *a*(x) = E[‖S‖² | x], *g*(x) the gradient of a window and
   *V* = E‖*g*(x) − ∇J‖², the predicted noise is equation (2) of the paper divided
   by *B* for `independent`, and for the two groups of `rloo`
   *V*/2 + E[*a*(x) Var(R | x) + ‖*g*(x)‖²] / (2 × 7).
   The moments come from 1,500 other windows. *Supported* if the prediction is
   within 25% of the measured noise in at least 81 of the 90 comparisons. Every miss
   is listed, and a comparison that cannot be computed is a miss.
2. **Shared path.** The noise of `independent` over that of `rloo`, with the 2.5th and
   97.5th percentiles of 20,000 bootstrap ratios as its interval. Each resamples the
   1,000 batches of both arms separately (numpy seed 70,300). *Supported* on a panel
   if the interval lies above one in all nine cells. A ratio with a noise estimate of
   zero or less does not count as support.

### 8.2 Q2: training gap

Q2 is about how far training gets, so it uses the **last** policy of every fit,
scored on its own training sessions. The checkpoint of §6 is printed beside it.

1. **Gap.** For each arm, network, signal and history: the paired difference in
   growth from `path`, with a *t* interval over seeds. No test.
2. **Order.** Prediction: at the same number of samples, the noisier an arm's
   estimator, the less the arm gains in training. For seeds 100 to 119 and each of
   four cells (none or strong signal, flat or shared, 4,025 sessions), take
   Spearman's correlation over the six sampled arms between training growth and
   minus the noise at the starting policy. The noise is that of Q1's planted cells;
   `grpo` and `gspo` take the value of `rloo`; ties get average ranks. Average the
   four cells of a seed. *Supported* if a one-sided *t* test over the 20 seeds
   rejects a mean of zero at 5% **and** the mean is at least 0.5. The planning runs
   gave 0.57 over three seeds. Support is an association and does not show that
   noise is the cause.
3. **More samples.** `ppo`, `grpo` and `rtg` with 160 windows a batch (20 groups),
   595 batches, 1,999,200 steps, seeds 100 to 109, the same four cells. The change in
   growth from the standard budget gets an interval, no test.

### 8.3 Q3: a planted signal

Five contrasts, two-sided:

1. `grpo` − `ppo`
2. `rloo` − `independent`
3. `gspo` − `grpo`
4. `path` − `ppo`
5. `path` − `grpo`

**Primary family:** the five contrasts on both networks; strong signal, 4,025
sessions, seeds 100 to 139. Ten paired *t* tests of growth over 1/N on the test
market. The arms of a seed share its markets.

Everything else in Q3 gets intervals only: none and medium signal, 26,000
sessions, the slow signal, `grpo` − `rloo`, and every arm against 1/N and against
the rule.

### 8.4 Q4: real returns

Differences of Sharpe ratios on the 16,065 test sessions: the five contrasts,
two-sided, and the eight arms against 1/N, one-sided.

- **Test.** The studentised circular block bootstrap of
  [R7](../r7-wang-zhang-retest/preregistration.md) (§7.2 there) with a fixed block
  of 126 sessions and 20,000 resamples. With *t* and *t*\* as that code returns
  them, the two-sided p-value is (1 + #{|*t*\*| ≥ |*t*|}) / 20,001 and the one-sided
  one (1 + #{*t*\* ≥ *t*}) / 20,001. The interval is that code's `ci95`.
- **Two generator seeds,** 0 and 1. Holm runs for each. *Different* needs both to
  reject. Seed 0 gives the printed interval.
- **Against 1/N:** an arm *beats 1/N* if its difference is positive and both seeds
  reject after Holm. Otherwise the report says that no edge was shown.
- **What the test assumes.** It treats the policies as given. Its interval does not
  cover what training on another history would have produced.
- **Deflated Sharpe ratio.** Printed for each arm with 144 trials, the
  configurations tuned on the industries, and the leaderboard's variance rule. It
  decides nothing.

**Why not R7's automatic block.** On resampled returns from before 1963 its median
is one to eight sessions. With blocks that short, |*t*| exceeds 1.96 in 7 to 9% of
simulations in which nothing is true. The bootstrap with a fixed block rejects a
true null at the 5% level in this share of simulations:

| Block | Returns of 1926 to 1962 | Returns of 1946 to 1962, calmer and more autocorrelated |
| --- | ---: | ---: |
| 63 sessions | 4.9 to 5.6% | 5.7 to 6.4% |
| 126 sessions | 4.7 to 5.1% | 5.3 to 6.0% |

These are single tests with 2,000 resamples. The rule with two generator seeds and
Holm's method was not simulated.

### 8.5 The direction of FRPO's claim

From contrast 2 alone.

- **Planted markets.** *Same direction* if `rloo` − `independent` is different and
  positive on both networks, *opposite* if different and negative on both, *mixed*
  if different with opposite signs, *inconclusive* otherwise.
- **Real returns.** *Same direction* or *opposite* by the sign if the contrast is
  different, *inconclusive* otherwise.

### 8.6 Gates

**Agreement, before any run.** All six must hold:

1. The batched account equals `PortfolioEnv` within 1e-12.
2. The unbiased arms average to the computed gradient. This is checked on
   `us-sectors` training sessions at the starting policy of seed 1, on both networks,
   for `independent` (unbiased form), `rloo` and `rtg`, with 500 batches of 2,000
   rollouts each. From each batch's estimate a separate computed estimate from 2,000
   windows is subtracted. The difference is projected on a reference gradient *g* and
   divided by ‖*g*‖². The mean must lie within three standard errors of zero, and the
   standard error must be at most 0.1. The number of batches is not raised to pass.
3. The gradient of `path-mean` equals central finite differences within 1e-4.
4. `gspo` equals `grpo` on one-session windows.
5. A saved policy replays exactly.
6. On the industry panel an order decided at *t* earns nothing before *t* + 2.

**Placebo, before any contrast is computed.** For each network, we take the growth
of the placebo's chosen checkpoint minus that of its starting policy on the test
market, over the 20 seeds. If a one-sided paired *t* test of a positive mean gives p
below 0.01, we look for a leak first and report what we find. Picking a checkpoint
on validation data can produce a small gain without one, so only a leak that a test
shows is a bug (§11). Without one the study goes on.

## 9. Smallest effects

**Q3.** Holm rejects any contrast whose own p-value is below 0.5%, whatever the
other nine are. So this table is on the safe side. The spreads come from three
planning seeds, which say little about a spread, and the smallest ones are
probably too small.

| Contrast, points a year | Network | Planning mean | Spread over seeds | Found with 80% power | The same if the spread is 1.5 times larger |
| --- | --- | ---: | ---: | ---: | ---: |
| `grpo` − `ppo` | flat | +0.7 | 0.3 | 0.2 | 0.3 |
| `grpo` − `ppo` | shared | +4.5 | 4.9 | 3.0 | 4.5 |
| `rloo` − `independent` | flat | +1.3 | 0.2 | 0.1 | 0.1 |
| `rloo` − `independent` | shared | +10.2 | 1.3 | 0.8 | 1.2 |
| `gspo` − `grpo` | flat | +1.2 | 1.4 | 0.9 | 1.3 |
| `gspo` − `grpo` | shared | −4.0 | 5.7 | 3.5 | 5.2 |
| `path` − `ppo` | flat | +8.6 | 2.7 | 1.6 | 2.4 |
| `path` − `ppo` | shared | +16.6 | 1.1 | 0.7 | 1.0 |
| `path` − `grpo` | flat | +7.9 | 2.5 | 1.5 | 2.3 |
| `path` − `grpo` | shared | +12.2 | 4.2 | 2.6 | 3.9 |

The interval of the widest contrast would be ±1.8 to ±2.8, so it can be called
*small* only if its estimate is close to zero.

**Q4.** Share of simulated tests that reject. The simulation resamples returns from
1926 to 1962 to 16,065 sessions and compares two series that hold 1/N plus tilts
without information. Levels are Holm's first step in each family (1% for the
contrasts, 0.625% against 1/N) and 5%.

| Test | Correlation | Level | No difference | 0.05 | 0.10 | 0.15 | 0.20 | Half interval |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Contrast, two-sided | 0.95 | 1% | 0.008 | 0.10 | 0.39 | 0.80 | 0.96 | ±0.09 |
| Contrast, two-sided | 0.99 | 1% | 0.010 | 0.48 | 0.99 | 1.00 | 1.00 | ±0.04 |
| Contrast, two-sided | 0.95 | 5% | 0.050 | 0.23 | 0.62 | 0.93 | 0.99 | ±0.09 |
| Contrast, two-sided | 0.99 | 5% | 0.047 | 0.75 | 1.00 | 1.00 | 1.00 | ±0.04 |
| Against 1/N, one-sided | 0.95 | 0.625% | 0.005 | 0.10 | 0.40 | 0.83 | 0.97 | ±0.09 |
| Against 1/N, one-sided | 0.99 | 0.625% | 0.006 | 0.49 | 0.99 | 1.00 | 1.00 | ±0.04 |
| Against 1/N, one-sided | 0.95 | 5% | 0.051 | 0.32 | 0.73 | 0.97 | 0.99 | ±0.09 |
| Against 1/N, one-sided | 0.99 | 5% | 0.050 | 0.82 | 1.00 | 1.00 | 1.00 | ±0.04 |

There were 6,000 simulations a cell without a difference and 1,000 with one, with
2,000 resamples and one generator seed. The simulated series pay no fees and are
not trained, so the table is a planning estimate and does not prove the error rate
for trained policies. How close our arms will be to each other is not known. The
leaderboard's agents have a correlation of 0.98 to 0.995 with 1/N, and arms that
learn more will have less.

Scripts and outputs: [`prereg-observations/power/`](prereg-observations/README.md).

## 10. Sensitivity

No sensitivity changes a verdict. All but one reuse the trained policies.

- **Delay (Q4).** Every order is filled five sessions later, at *t* + 6. The policy
  sees the holdings of the delayed account, and orders carry over a refit. If an
  arm beats 1/N and its delayed difference is zero or less, the report says that
  the edge may come from stale prices.
- **Weekly (Q4).** Sharpe ratios of returns compounded within calendar weeks,
  incomplete weeks at the ends dropped, times √52.
- **Before and from 1998 (Q4).** Slices of the same series; 8,813 and 7,252 sessions.
- **Fees (Q4).** Decisions and accounts replayed at 0 and 20 bp.
- **Last checkpoint** (Q3, Q4) in place of the one validation picked.
- **Other network (Q4).** `ppo`, `grpo` and `path` on the network that was not
  chosen, with its own tuned settings. This one needs extra fits.
- **Signed-rank tests (Q3)** beside the *t* tests, zeros dropped.

## 11. Runs, failures and compute

Runs go in this order. Steps 1 to 7 answer the four questions and come to about 13
CPU-hours. The cap is 30 and stops everything: if a question's runs are incomplete
then, the report says so and gives no verdict on it. What did not run is listed.

| | Step | Seeds | Fits | CPU-hours |
| ---: | --- | --- | ---: | ---: |
| 1 | Agreement gates | 1 | – | 0.7 |
| 2 | Tuning: 8 arms × 9 × 2 networks, planted and industries | 200–204 | 1,440 | 3.6 |
| 3 | Placebo: strong, 4,025 sessions, both networks | 100–119 | 40 | 0.1 |
| 4 | Q3: strong, 4,025 sessions, 8 arms, both networks | 100–139 | 640 | 1.6 |
| 5 | Q2: no signal, 4,025 sessions, 8 arms, both networks | 100–119 | 320 | 0.8 |
| 6 | Q1: 45 cells | 300 | 30 | 2.1 |
| 7 | Q4: 8 arms × 13 blocks | 100–109 | 1,040 | 3.8 |
| 8 | Medium, 4,025; none, medium and strong, 26,000; 8 arms, both networks | 100–119 | 1,280 | 3.5 |
| 9 | Ten times the samples: 3 arms, both networks, none and strong | 100–109 | 120 | 2.3 |
| 10 | Slow signal, 4,025 sessions, 8 arms, both networks | 100–119 | 320 | 0.9 |
| 11 | Shipped `ppo`: none, medium and strong, both histories | 100–109 | 60 | 0.7 |
| 12 | Other network in Q4: 3 arms × 13 blocks | 100–109 | 390 | 1.4 |
| 13 | Ranked tasks: 8 arms × 3 panels | 100–104 | 120 | 0.6 |
| | **Total** | | **5,800** | **22.1** |

- **Compute** is user plus system time over all processes, diagnostics, scoring and
  repeated work included. The estimates use speeds measured in planning. A laptop
  runs at most three processes. No GPU, purchase or paid API.
- **Failed fits.** A fit stops at its first non-finite loss, gradient or weight. The
  best checkpoint saved before that is used, or the starting policy if there is
  none. Failures are counted in the report. No seed is replaced.
- **Interrupted fits** start again from their first batch.
- **Bugs.** A bug found after results exist is described with a test that shows it
  and a list of the runs it affects, before any of them is repeated. Both versions
  are published. A change of a question, a measure or a rule is an addendum and not
  a bug fix.
- **No interim changes.** Seeds, margins, families and grids are fixed at the merge.

## 12. Differences

**From the [lab protocol](../../.plan/lab-protocol.md):**

- The industries fill at the next close and not at the next open, because they have
  no opens.
- The studentised bootstrap with a fixed block replaces the stationary bootstrap.
- The words of §8 replace the verdict table, which is for published claims with a
  stated value. The deflated Sharpe ratio is printed and decides nothing.
- There is no L1 replication: this is our own study, and FRPO's code was announced
  but not linked on 2026-12-22. We look again before the merge.

**From the plan (#182) and the paper draft (#183) as first merged.** Both are
brought in line with this file:

- `crypto-majors` is dropped. Its coins list and delist during the sample, which the
  batched account does not support, and no test rested on it.
- Planted validation has 1,456 sessions, so that three stretches are scored.
- The planning runs scored the last policy. Q3 and Q4 score the one that validation
  picks.
- The order rule of Q2 compares arms at one budget. Across budgets it could pass
  because more samples help, whatever the noise.
- "No difference" is now *small*.
- The live track is not part of this registration.

## 13. Files and inputs

| Path | Content |
| --- | --- |
| `rl/bench/policies/group_pg.py` | batched account, the arms, one policy class that saves and replays |
| `tests/test_group_pg.py` | the agreement gates; the second runs in full as a script |
| `reports/r8-policy-gradient-reference/evidence/` | market generator, industry loader, runners, results of every seed, manifest |

The code merges after this file is final and before any run. Its pull request holds
the full job list, the library versions and the hash of every input; a new download
with another hash is not used. `rl/bench/tasks.py`, `gym_env.py` and `offline.py`
are not edited, because their bytes are in the hashes of existing entrants.

| Input | SHA-256 |
| --- | --- |
| French, 12 industries, daily, the CSV | `e9ca4bc6b427370242d8712b7afc017de04e565a7fd42d5c28d27b47e2936540` |
| `us-sectors` to 2014-12-31, 4,025 rows, `MarketData.sha256()` | `42a2f7ad9a04fc80bff14f4e896423bc3444091dc66533bc87e5f4281e785d25` |
| `us-multi-asset` to 2014-12-31, 2,517 rows, `MarketData.sha256()` | `ef04ab5212003b46b56025825c7a6b2fc951d06b8dd1e0cc8376e9dfad2e0aa4` |

The industry file stays out of the repository: its licence allows summary
statistics and figures only.

## 14. Schedule

| Dates | Step |
| --- | --- |
| To 2027-01-08 | Comments |
| 01-11 to 01-15 | [#186](https://github.com/BichengWang/RL-pricing/issues/186) settled, literature search repeated, draft note removed |
| 01-18 to 01-29 | Code and gates |
| 02-01 to 02-12 | Runs, in the order of §11 |
| 02-15 to 03-01 | Paper with the results |
| 04-15 | Report |

Dates are proposals, and those of the study move if #186 takes longer. An ICLR
workshop paper is planned for 2027-02-01
([#188](https://github.com/BichengWang/RL-pricing/issues/188)). It has the theory and
the planning runs, and no result of this study.

The authors of FRPO get the draft seven days before any result that bears on their
claim is public, arXiv included. If the new search finds a study that already
answers these questions, this one becomes a replication and says so in its title.
