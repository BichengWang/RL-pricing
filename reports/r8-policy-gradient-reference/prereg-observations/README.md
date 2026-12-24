# Planning files of R8

Scripts and outputs that existed before the registration, byte for byte. They are
the evidence behind the planning numbers in the registration, the
[plan](../../../.plan/new-rl-algorithms.md) and the
[paper draft](https://github.com/BichengWang/financial-agent/tree/main/docs/paper).
They are not the study's code, and no study result comes from them.

Check them with `shasum -a 256 -c SHA256SUMS` in this folder. The same hashes are
in [`pilots.json`](https://github.com/BichengWang/financial-agent/blob/main/docs/paper/pilots.json),
which the paper's numbers come from.

They ran on the repository at `efabee1`, float64, one thread, on an Apple M5. The
scripts expect three folders beside them that are not here: `repo/`, a clone at
that commit; `bench/`, the benchmark's data cache (`RL_PRICING_DATA`); and
`french/`, the industry file of the registration's §5.2, which may not be
redistributed.

| Files | What they do | Used in |
| --- | --- | --- |
| `lib.py` | Batched account, Dirichlet policy, advantages, planted markets | everything below |
| `runs.py`, `queue.txt`, `runs.jsonl`, `runs10x.jsonl`, `rules.json` | Learning runs on planted markets, corrected pass | paper, tables 3 to 5, figure 2 |
| `p5_noise.py`, `p1_gradients_fn.py`, `p5.json` | Noise of each estimator for eight network policies | paper, table 2 |
| `p7_sb3.py`, `p7.jsonl` | The shipped PPO entrant on the strong-signal market | paper, section 5 |
| `p1_gradients.py`, `p1.json` | First gradient and account checks | plan |
| `p4_power.py`, `p4.json` | The plan's approximate power | plan |
| `plan_numbers.py`, `plan_numbers.out` | Every number of the plan | plan |
| `export_pilots.py` | Writes the paper's `pilots.json` | paper |
| `theory/check_closed_form.py`, `closed_*.json`, `divisor_*.json` | The exact formulas against simulation, and GRPO's divisor | paper, figure 1 |
| `theory/check_networks.py`, `networks.json` | The covariance formulas on the eight network policies | paper, table 2 |
| `theory/planted_noise.py`, `planted_noise.jsonl`, `one_curve.py` | Noise on the pilots' own markets, and the order of training gains | paper, figure 2 |
| `theory/account.py`, `account.json` | The batched account against `PortfolioEnv` | paper, appendix B |
| `power/power_q3.py`, `q3.json` | Smallest differences of the Q3 contrasts | registration §9 |
| `power/power_q4.py`, `q4.json`, `q4_1946.json` | Error rate and power of the Q4 test with blocks of 126 sessions; the second file has the error rate on returns from 1946 to 1962 | registration §8.4, §9 |
| `power/q4_63.json`, `q4_63_1946.json` | The same with blocks of 63 sessions, tried first | registration §8.4 |
| `power/size_q4.py`, `size_q4.out`, `power_q4_auto.py` | Error rate by block length without the bootstrap, and why the automatic length is not used | registration §8.4 |
| `checks/agreement.py`, `agreement_flat.json`, `agreement_shared.json` | The second agreement gate with other random streams: the planning code passes it, with a largest deviation of 2.1 standard errors | registration §8.6 |
| `checks/industry_panel.py`, `industry_panel.json` | Timing of orders, features and speed on the industry panel to 1954; no result of a policy is printed or stored | registration §5.2, §11 |
| `first-pass/` | The pass that a review found faults in: seeds shared one test market, the signal was scaled by each draw, and weights below 1e-12 were lifted | disclosed, not used |
