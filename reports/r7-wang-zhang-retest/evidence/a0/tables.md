# R7 A0 — post hoc readings of committed records

No training, backtest or data download. See `summary.json` for the complete outputs.

## T1 — v1 cell trace

| v1 table | Matches | Total | JSON key |
|---|---|---|---|
| table4 | 70 | 72 | `A0.1.tables.table4` |
| table3 | 63 | 63 | `A0.1.tables.table3` |

## T6 — family F-1N (ensemble estimand)

| Setup | Agent | Δ Sharpe | Primary p | Holm p | Block | Full blocks | JSON key |
|---|---|---|---|---|---|---|---|
| A | a2c | 0.0359258 | 0.39863 | 1 | 10 | 50 | `A0.4.primary.seed_0.cells.A.a2c` |
| A | ddpg | 0.117228 | 0.312234 | 1 | 12 | 42 | `A0.4.primary.seed_0.cells.A.ddpg` |
| A | ppo | 0.15096 | 0.335283 | 1 | 7 | 72 | `A0.4.primary.seed_0.cells.A.ppo` |
| A | sac | 0.22134 | 0.148643 | 1 | 34 | 14 (few blocks) | `A0.4.primary.seed_0.cells.A.sac` |
| A | td3 | 0.0948917 | 0.223989 | 1 | 35 | 14 (few blocks) | `A0.4.primary.seed_0.cells.A.td3` |
| B | a2c | -0.110786 | 0.767462 | 1 | 1 | 504 | `A0.4.primary.seed_0.cells.B.a2c` |
| B | ddpg | 0.00076811 | 0.498225 | 1 | 1 | 504 | `A0.4.primary.seed_0.cells.B.ddpg` |
| B | ppo | -0.108499 | 0.730063 | 1 | 1 | 504 | `A0.4.primary.seed_0.cells.B.ppo` |
| B | sac | 0.219533 | 0.118194 | 1 | 13 | 38 | `A0.4.primary.seed_0.cells.B.sac` |
| B | td3 | -0.0420257 | 0.651267 | 1 | 12 | 42 | `A0.4.primary.seed_0.cells.B.td3` |
| C | a2c | -0.0849217 | 0.829759 | 1 | 22 | 22 | `A0.4.primary.seed_0.cells.C.a2c` |
| C | ddpg | -0.396014 | 0.9991 | 1 | 4 | 126 | `A0.4.primary.seed_0.cells.C.ddpg` |
| C | ppo | -0.127813 | 0.911254 | 1 | 19 | 26 | `A0.4.primary.seed_0.cells.C.ppo` |
| C | sac | -0.434041 | 0.99995 | 1 | 1 | 505 | `A0.4.primary.seed_0.cells.C.sac` |
| C | td3 | -0.402001 | 0.99225 | 1 | 13 | 38 | `A0.4.primary.seed_0.cells.C.td3` |

Bootstrap stability: no cell crossed 0.05.

## T7 — precision and power

| Setup | Agent | SE | MDE80 | MDE80, Holm | Implied edge | Power | Power, Holm | JSON key |
|---|---|---|---|---|---|---|---|---|
| A | a2c | 0.31533 | 0.784061 | 1.1209 | -0.28487 | — | — | `A0.5.power.by_cell.A.a2c` |
| A | ddpg | 0.300492 | 0.747167 | 1.06815 | 0.27513 | 0.232922 | 0.0361317 | `A0.5.power.by_cell.A.ddpg` |
| A | ppo | 0.453515 | 1.12765 | 1.6121 | -0.0148701 | — | — | `A0.5.power.by_cell.A.ppo` |
| A | sac | 0.29065 | 0.722694 | 1.03317 | 0.22513 | 0.192074 | 0.0262824 | `A0.5.power.by_cell.A.sac` |
| A | td3 | 0.207613 | 0.516224 | 0.737996 | 0.26513 | 0.356506 | 0.0754994 | `A0.5.power.by_cell.A.td3` |
| B | a2c | 0.153634 | 0.382007 | 0.546118 | -0.28487 | — | — | `A0.5.power.by_cell.B.a2c` |
| B | ddpg | 0.189445 | 0.471051 | 0.673417 | 0.27513 | 0.423651 | 0.103697 | `A0.5.power.by_cell.B.ddpg` |
| B | ppo | 0.174068 | 0.432816 | 0.618756 | -0.0148701 | — | — | `A0.5.power.by_cell.B.ppo` |
| B | sac | 0.186179 | 0.462931 | 0.661807 | 0.22513 | 0.331547 | 0.066311 | `A0.5.power.by_cell.B.sac` |
| B | td3 | 0.132267 | 0.328878 | 0.470166 | 0.26513 | 0.640447 | 0.239303 | `A0.5.power.by_cell.B.td3` |
| C | a2c | 0.0880178 | 0.218854 | 0.312874 | -0.29078 | — | — | `A0.5.power.by_cell.C.a2c` |
| C | ddpg | 0.121251 | 0.301487 | 0.431007 | 0.26922 | 0.717523 | 0.311113 | `A0.5.power.by_cell.C.ddpg` |
| C | ppo | 0.0947908 | 0.235695 | 0.33695 | -0.0207805 | — | — | `A0.5.power.by_cell.C.ppo` |
| C | sac | 0.114025 | 0.283521 | 0.405323 | 0.21922 | 0.609378 | 0.214618 | `A0.5.power.by_cell.C.sac` |
| C | td3 | 0.156161 | 0.388291 | 0.555102 | 0.25922 | 0.506022 | 0.146147 | `A0.5.power.by_cell.C.td3` |

## T9 — 2021 reference points

| Reference | Annual return | Cumulative return | Sharpe | MDD | JSON key |
|---|---|---|---|---|---|
| spy | 0.244922 | 0.551180 | 0.997196 | -0.337173 | `A0.7.spy` |
| one_over_n | 0.285151 | 0.653259 | — | — | `A0.7.one_over_n` |
| basket_100_shares_each | 0.382089 | 0.912625 | — | — | `A0.7.basket_100_shares_each` |
| cash | 0 | 0 | — | — | `A0.7.cash` |
| one_pass_ddpg | 38.394% | 91.775% | 1.36 | -23.943% | `A0.7.one_pass_ddpg` |

## T10 — deflated Sharpe (normal moments, variance floor)

| Agent | Stored Sharpe | N=4 | N=21 | N=46 | Break-even N | PSR vs 1/N | JSON key |
|---|---|---|---|---|---|---|---|
| a2c | 0.821682 | 0.543688 | 0.223983 | 0.139996 | 1 | 0.344628 | `A0.6.agents.a2c.moments.normal.floored.Var-1` |
| ppo | 1.09479 | 0.689722 | 0.354564 | 0.243719 | 1 | 0.494308 | `A0.6.agents.ppo.moments.normal.floored.Var-1` |
| ddpg | 1.38427 | 0.816713 | 0.514135 | 0.387555 | 2 | 0.653188 | `A0.6.agents.ddpg.moments.normal.floored.Var-1` |
| td3 | 1.36885 | 0.810898 | 0.505466 | 0.379252 | 2 | 0.645136 | `A0.6.agents.td3.moments.normal.floored.Var-1` |
| sac | 1.32674 | 0.79444 | 0.481782 | 0.356859 | 2 | 0.622813 | `A0.6.agents.sac.moments.normal.floored.Var-1` |
