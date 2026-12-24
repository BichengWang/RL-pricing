# P2.9: new RL algorithms on top of arXiv v2

Status: proposed 2026-12-22, **on hold since 2026-12-24**. Nothing is registered,
and no study run has started. None starts before the industry data and the compute
cap are approved ([#186](https://github.com/BichengWang/RL-pricing/issues/186)).

It is report R8 and a paper of its own by Bicheng Wang and Yue Wu
([`decisions.md`](decisions.md), 2026-12-23 and 12-24). The paper is drafted in
[financial-agent](https://github.com/BichengWang/financial-agent/tree/main/docs/paper)
and goes to an ICLR workshop first
([#188](https://github.com/BichengWang/RL-pricing/issues/188)). The registration is
drafted in [#184](https://github.com/BichengWang/RL-pricing/pull/184); comments go
there. Owner: Bicheng Wang.

Changed on 2026-12-23, while writing the draft: the noise of the sampled learning
signals now has a formula, exact for a simple policy with linear rewards and
approximate for networks. The planning runs match it without a fitted constant, so
Q1 tests it too. It suggests an order for the training gains, which joins
Q2 as a hypothesis.

## The question

[arXiv v2](paper-v2.md) compares five actor-critic agents. Five seeds do not
order them, none shows an edge over 1/N, and a two-year window has too little
power to say more. This study adds the group-based algorithms from
language-model training, GRPO and GSPO, and asks:

> Do the new algorithms beat PPO in a portfolio backtest, and is the algorithm
> what holds the result back?

The second half can be answered because of something our backtest, like most daily
ones, already assumes: our trades do not move prices. The reward is then a known function of
the weights, and its gradient along a given price path can be computed by
back-propagating through the account. PPO, GRPO and GSPO work from noisy
estimates made from the rewards of sampled actions. The computed gradient is the
reference that v2 did not have. It lets us look at two gaps separately:

- **Training gap:** what an algorithm learns on its own training sessions,
  against the computed gradient.
- **Generalisation gap:** what is learned in training and gone on new data.

## What is known

Read in the primary sources on 2026-12-22.

| Finding | Source | What it leaves open |
| --- | --- | --- |
| Groups that share one price path beat groups on independent windows: 56.06% against 46.45% cumulative return on the DJIA 30, 2019-01 to 2021-08, means of ten seeds, with the method's auxiliary parts switched off | FRPO, [2611.07750](https://arxiv.org/abs/2611.07750), Table 4 | No interval on the difference, no computed-gradient arm, no 1/N arm; code announced, not yet linked |
| GRPO and GSPO beat PPO on limit-order-book data | [2605.25527](https://arxiv.org/abs/2605.25527) | One hour of one day; a group is an update batch, not a shared path; the authors note that they report no repeated-seed uncertainty |
| A GRPO variant with DAPO's clipping trades the Nasdaq-100 on news scores | [2505.06408](https://arxiv.org/abs/2505.06408) | One value per metric; in its code a group is ten actions drawn at one state and scored on the next day, not a shared path |
| Without a critic, GRPO trails PPO in classical control except on CartPole; with returns-to-go it is close to PPO on two of three robot tasks | [2511.03527](https://arxiv.org/abs/2511.03527), [2609.19850](https://arxiv.org/abs/2609.19850) | No market whose moves ignore the agent |
| A baseline may depend on an outside input without biasing the policy gradient, if the input ignores the actions | Mao et al., [1807.02264](https://arxiv.org/abs/1807.02264), Theorem 1 | Explains why a shared path can help; not applied to portfolios |
| Computed gradients need 50 to 1,000 times fewer samples in queueing control, and beat PPO in option hedging | [2409.03740](https://arxiv.org/abs/2409.03740), [2504.05521](https://arxiv.org/abs/2504.05521) | Simulated paths or recorded inputs of other systems. A portfolio has one price history |
| Training a trader directly on its return is old | [Moody and Saffell 1998](http://papers.neurips.cc/paper/1551-reinforcement-learning-for-trading.pdf), Jiang et al. [1706.10059](https://arxiv.org/abs/1706.10059), Zhang et al. [2005.13665](https://arxiv.org/abs/2005.13665) | Compared with Q-learning or with rules, not with policy-gradient RL |

We found no study that trains PPO, GRPO, GSPO and the computed gradient with one
network, one account and one data set on historical portfolio allocation. The
contribution is that controlled comparison. None of the algorithms is ours. The
registration repeats the search.

## What the pilots show

Planning runs of 2026-12-22 on the code at `efabee1`. They used training sessions
and planted markets only: no arm was scored on a validation or test window of
real data. Three seeds a cell, so read the sizes and not the digits. A first
pass was corrected after review; the registration commits both, with hashes.

**The code agrees with itself.** The batched account matches `PortfolioEnv`
to 1e-15, and the average of 120,000 same-path rollouts agrees with the computed
gradient (cosine 0.91 to 0.99, projection 0.95 to 1.06).

**Sampled signals are very noisy, and a shared path removes part of it.** Squared
error of a batch gradient at a fixed policy, as a multiple of the computed
gradient's, over `us-sectors` and `us-multi-asset`, windows of 21 and 63
sessions, before and after training, in groups of eight. All are unbiased, so the
multiple is also how many times more trajectories each needs. The reference's own
squared error is at most 1.2% of its squared length.

| Learning signal | Multiple |
| --- | ---: |
| Independent windows, mean of the other windows | 1,600 to 82,800 |
| Independent windows, critic fitted to the policy | 410 to 14,700 |
| Shared path, mean of the other rollouts (RLOO) | 54 to 1,070 |
| Shared path, returns-to-go | 32 to 560 |
| Computed gradient | 1 |

GRPO also divides by the group's standard deviation. That divisor follows the
market (correlation 0.87 to 0.96 with the window's cross-sectional volatility), so
GRPO tends to give calm windows more weight than RLOO does.

**On a market with a strong planted signal, the computed gradient had the highest
mean on new data.** A rule that knows the signal earns 27.2 points a
year of log growth over 1/N buy and hold after 5 bp fees, scored in stretches of
400 sessions that start in cash. The arms, on new data, after 200,000 steps at one
learning rate, by sessions of training history:

| Arm | Flat network: 4,025 | 16,000 | 64,000 | One scorer for every asset: 4,025 | 16,000 | 64,000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PPO | −1.5 | −1.5 | −0.2 | +4.4 | +3.6 | −0.5 |
| GRPO | −0.8 | +0.3 | +0.4 | +8.9 | +7.2 | +10.8 |
| Same-path returns-to-go | +0.6 | +0.7 | +1.3 | +11.5 | +13.4 | +12.2 |
| Computed gradient | +7.1 | +10.5 | +10.9 | +21.0 | +21.5 | +22.0 |

- GRPO's lead over PPO is not settled: it is behind in one of the three seeds.
  RLOO beats independent windows on both networks in every seed.
- The two networks differ by as much as many of the arms do. The planted signal is
  the same function of every asset, which favours the shared scorer.
- Longer history does little for the RL arms. More samples do: with ten times as
  many (one seed), GRPO goes from +5.8 to +10.8 and returns-to-go from +8.5 to
  +15.1 on the shared scorer.

**Without a signal, training gains do not carry over.** There the computed
gradient gains 38 points a year on its training sessions with the flat network
and ends 2.4 below 1/N on new data. The RL arms gain at most 4 in training and end
0.9 to 2.9 below. With ten times the samples, GRPO gains 18 and returns-to-go 35
in training, and they end 3.0 and 5.0 below.

**PPO's failure to beat 1/N says little about the market.** The shipped PPO
entrant, the one in v2's setup C, ended between 1.0 below and 1.0 above 1/N in six
runs on the strong-signal market.

None of this says that real returns hold a signal. That is Q4.

## Design

### Arms

| Arm | Learning signal |
| --- | --- |
| PPO | Advantage from a learned critic (GAE), independent windows; v2's algorithm, the reference |
| Independent windows | Window return minus the batch mean |
| RLOO | Window return minus the mean of the other rollouts on the same price path |
| GRPO | Window return minus the group mean, divided by the group's standard deviation; same path |
| GSPO | GRPO's signal, with one clipped ratio per window, the geometric mean of the daily ones |
| Same-path returns-to-go | RLOO day by day |
| **Computed gradient** | Back-propagation through sampled actions: the RL arms' objective |
| Computed gradient, mean action | Back-propagation without sampling |

The arms share the Dirichlet weight head, the 11 features, the account, the fees,
the window length, the number of environment steps, the starting weights of each
seed and the size of the tuning budget: nine configurations each, three learning
rates by three values of one setting of the arm's own (clip range for the RL
arms, weight decay for the computed gradient). Planted experiments run on two
networks, a flat one and one scorer applied to every asset. Q4 uses the one that
validation picks before 1963.

References: 1/N buy and hold (the benchmark), 1/N monthly, minimum variance and
the shipped Stable-Baselines3 PPO entrant. A placebo arm trains GRPO on
advantages shuffled within each group.

DAPO and SAPO are left out. They change how the likelihood ratio is clipped and
which groups count, and the noise in the learning signal stays; the clip range
is tuned instead. Training a language model is out of scope
([`decisions.md`](decisions.md), 2026-11-01).

Groups of actions drawn at one state and scored on the next day alone, as in the
code of 2505.06408, are left out too. They learn a different target: they ignore
that today's weights set tomorrow's fees. Every arm here learns from the growth of
the whole window.

### Data windows

| Panel | Train | Validation | Test | Role |
| --- | --- | --- | --- | --- |
| Planted markets (below) | 4,025 or 26,000 drawn sessions | 756 | 20,000 | The signal is known and new data are unlimited |
| 12 US industry portfolios, [Ken French library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), daily | From 1926-07-01, growing | The 3 years before each test block, to pick the checkpoint | 1963-01-01 to 2026-10-30 in 13 blocks of 5 years (the last is shorter), 16,065 sessions | Primary test on real returns |
| `us-sectors`, `us-multi-asset`, `crypto-majors` | As on the leaderboard | 2015–2017; crypto 2022 | 2018–2025; crypto 2023–2025 | Secondary: 45 learned entries were already scored on these windows |
| `paper-2021`, v2's setup C | 2000–2016 | 2017–2018 | 2019–2020 | Adds rows to v2's setup C table; descriptive |
| Live track | To the freeze | – | Sessions after publication | Forward check |

**Planted markets** resample the daily moves of `us-sectors` before 2015 in
blocks, keep each day's co-movement and give every day a random sign, so past
prices say nothing about the next day's direction; volatility still clusters. A
signal of known strength is then added. Every seed draws its own training, validation and test market.

**The industry portfolios** are re-formed every June from CRSP data that keep
firms which later delisted. They are series of returns with no opening prices,
and nobody can trade them directly. A decision at the close of session *t*
therefore trades at the close of *t* + 1 and first earns the return of *t* + 2,
one session later than the lab's next-open rule. A positive result says which
algorithm finds structure in these series, not that it can be traded: stale
prices in the early decades can look like predictability. So the same policies are
also scored with orders delayed by five more sessions, with Sharpe ratios from
weekly returns, and on the blocks from 1998 on. The library's terms allow
summary statistics, charts and figures and forbid redistribution, so the data
stay in the local cache and out of public CI. The registration records the file's
hash, because CRSP revisions change past returns.

### Questions and rules

| | Question | Measure |
| --- | --- | --- |
| Q1 | How noisy is each learning signal, and is the noise what the paper's formulas say? | Squared error of a batch gradient against the computed gradient over all training windows, at the same fixed policy; three training stages on every panel |
| Q2 | How large is the training gap, and is it ordered by passes over the history divided by noise? | Log growth over 1/N on the arm's own training sessions; PPO, GRPO and returns-to-go also with ten times the samples |
| Q3 | Does it find a signal that exists? | Annualised log growth over 1/N on the seed's own test market, with no, a medium and a strong signal; 40 seeds in the primary cells, 20 elsewhere |
| Q4 | Does it pay on real returns? | Sharpe difference on the industry panel, 1963–2026, returns averaged over ten seeds |

Five contrasts, two-sided:

1. GRPO against PPO
2. RLOO against independent windows
3. GSPO against GRPO
4. Computed gradient against PPO
5. Computed gradient against GRPO

- **Q1** isolates the learning signal. A shared path helps if the 95% interval of
  independent-window error over shared-path error is above 1 on every panel. Q2
  to Q4 compare whole training procedures, which also differ in updates per batch.
- **Q3's family** is the five contrasts on both networks at the strong signal and
  4,025 sessions: ten tests, Holm-adjusted. Other strengths, lengths, the slow
  signal (63-day momentum) and GRPO against RLOO are secondary and get intervals
  only.
- **Q4 has two Holm families:** the five contrasts, and the eight arms against
  1/N. The test is the studentised block bootstrap registered for R7, in place of
  the protocol's stationary bootstrap.
- **"No difference"** means a 95% interval inside ±3 points a year (Q3) or ±0.15
  Sharpe (Q4). At 16% volatility the second is about 2.4 points a year. A wider
  interval that holds zero is inconclusive, and is called that. These statements
  are per contrast and not adjusted.

Contrast 2 also bears on FRPO's published claim. It tests the direction on other
data, under its own rule in the registration, and gives no verdict on the size
they report. The authors get the draft seven days before publication, as
[`lab-protocol.md`](lab-protocol.md) requires.

Every arm runs on every panel in one pass, whatever the earlier questions show.
Settings are tuned once, on separate planted seeds and on the industry sessions
before 1963. After that the validation years only pick a checkpoint, as on the
leaderboard, and the ranked tasks reuse the industry settings.

### What each outcome means

| What the intervals show | What we would write |
| --- | --- |
| GRPO beats PPO on planted markets and on real returns | The new algorithm improves on v2's PPO at these budgets; contrast 5 says how far it is from the computed gradient |
| GRPO beats PPO on planted markets, and the interval on real returns is wide | The algorithm matters when there is a signal to learn; whether the gain transfers stays open |
| The computed gradient beats PPO and GRPO on real returns | At these budgets a sampled policy gradient cost this backtest something |
| The computed gradient wins in training and not on new data | Its extra fit did not carry over here. The ten-times runs show whether RL does the same with more samples |
| Nothing can be told apart, planted or real | No difference where the interval is inside the margin, and inconclusive where it is wider |

We publish whichever rows come out.

### Smallest effects

Planning approximations; the registration replaces them with power simulated under
its own tests, Holm included.

- **Q3.** Over three pilot seeds the contrasts spread by 0.2 to 5.7 points a year.
  Forty seeds then detect 0.1 to 2.5 points (two-sided 5%, 80% power), and up to
  3.3 at Holm's first step.
- **Q4.** If days were independent, the paired standard error of a Sharpe
  difference would be about √(2(1 − ρ)/years), with ρ the correlation of the two
  return series. The leaderboard's agents track 1/N at ρ of 0.98 to 0.995 on the
  ETF tasks; arms that learn more will track it less. Detectable difference at the
  same power, before Holm:

| ρ | 2 years (v2) | 8 years (ETF tasks) | 63.8 years (industry panel) |
| ---: | ---: | ---: | ---: |
| 0.99 | 0.28 | 0.14 | 0.05 |
| 0.95 | 0.63 | 0.31 | 0.11 |

## Code

- `rl/bench/policies/group_pg.py`, new: a batched account in torch, the arms,
  and one policy class that saves and replays like the offline entrants.
- Tests: the account equals `PortfolioEnv`; a delayed order earns nothing before
  *t* + 2; the unbiased arms agree with the computed gradient in the limit; GSPO
  equals GRPO on one-step windows; a frozen policy replays exactly.
- The industry loader and the planted-market generator live in the report
  folder. `rl/bench/tasks.py` is not edited: its bytes are in the `code_sha256` of
  every submission, R3's and R6's included. Neither are `gym_env.py` and
  `offline.py`, which are in the hashes of the frozen RL entrants.

## Compute

About 5,400 fits and 20 CPU-hours at the pilots' speed (3 to 15 seconds for a
200,000-step fit on one M5 core), or seven hours on three processes. No GPU,
API spend or purchase.

| Part | Fits | CPU-hours |
| --- | ---: | ---: |
| Q1: gradient noise | – | 1.0 |
| Q2 and Q3: planted markets, slow signal, placebo | 2,600 | 6.2 |
| Q2: ten times the samples, for PPO, GRPO and returns-to-go | 120 | 2.3 |
| Shipped PPO on the planted markets | 60 | 0.7 |
| Tuning, planted and industry before 1963 | 1,440 | 4.0 |
| Q4: industry walk-forward, 13 blocks, ten seeds | 1,040 | 5.1 |
| Q4: ranked tasks and v2's window, five seeds | 160 | 0.8 |

The registration draft counts again and gets 22 CPU-hours. Proposed cap: 30
CPU-hours, not approved yet
([#186](https://github.com/BichengWang/RL-pricing/issues/186)).

## Order and dates

Dates are proposals. Those of the study hold if #186 is settled by 2027-01-15, when
the laptop is also done with R5's L2 runs.

| Dates | Step |
| --- | --- |
| To 2027-01-08 | Comments on this plan, the draft and the registration draft |
| To 02-01 | The ICLR 2027 workshop version of the paper, from the theory and the planning runs ([#188](https://github.com/BichengWang/RL-pricing/issues/188)) |
| 01-11 → 01-15 | Registration in its own pull request, with every planning script and output hashed in `prereg-observations/`; the literature search repeated |
| 01-18 → 01-29 | Code and tests, after the registration merges |
| 02-01 → 02-05 | Q1 to Q3 |
| 02-08 → 02-12 | Q4 in one pass; GRPO and the computed gradient frozen for the live track |
| 02-15 → 03-01 | Full paper with the results; a journal comes after ICLR ([#189](https://github.com/BichengWang/RL-pricing/issues/189)) |
| 04-08 | Draft report to FRPO's authors |
| 04-15 | Report and arXiv version published |

Venues and their dates are in the paper's
[`README.md`](https://github.com/BichengWang/financial-agent/blob/main/docs/paper/README.md).

## Relation to v2 and the lab paper

- **v2 does not change.** It corrects one paper on existing evidence, and the
  2026-11-29 decision keeps new runs out of it. This study cites v2 as its
  starting point.
- **Forward retraining,** the method in v1's title, stays untested. The 13 refits
  on the industry panel are walk-forward, but every arm is refitted the same way,
  so they do not measure what retraining adds.
- **P3.1,** the lab paper, may cite this study in one row and reprints none of its
  tables.

## Risks

| Risk | Mitigation |
| --- | --- |
| Someone publishes this comparison first; FRPO is seven weeks old | The search is repeated at registration, and the claim shrinks to a replication if one exists |
| Our PPO is weaker than the usual one | The shipped Stable-Baselines3 PPO runs on the same planted markets as an anchor. It differs in head, horizon and discounting, so it is not a matched arm |
| The planted signal favours one arm or one network | Three strengths, one of them zero; a slow signal beside the fast one; two networks |
| A century-old sample is not today's market | The split at 1998 is fixed here, before any run |
| Nine configurations by eight arms is a search | Equal budgets, tuned before 1963, every configuration in `trials` |
| The laptop has no fan | Three processes at most, checkpoints under `~/.cache/paper-runs`, and the compute cap is not raised after the start |

## Sources beyond the table

GRPO [2402.03300](https://arxiv.org/abs/2402.03300); GSPO
[2507.18071](https://arxiv.org/abs/2507.18071); DAPO
[2503.14476](https://arxiv.org/abs/2503.14476); SAPO
[2511.20347](https://arxiv.org/abs/2511.20347); the divisor's bias, Liu et al.
[2503.20783](https://arxiv.org/abs/2503.20783); RLOO, Ahmadian et al.
[2402.14740](https://arxiv.org/abs/2402.14740); gradients of Dirichlet samples,
Figurnov et al. [1805.08498](https://arxiv.org/abs/1805.08498); when computed
gradients mislead, Suh et al. [2202.00817](https://arxiv.org/abs/2202.00817); why
back-propagated trading policies count as RL, Godin
[2607.13353](https://arxiv.org/abs/2607.13353).
