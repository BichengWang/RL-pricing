# Leaderboard

Can deep RL beat 1/N? Every row is traded by the same causal execution model (signal at close *t*, fill at open *t+1*, proportional fees, long-only, no leverage). Negative results stay in.

## Historical track

Fixed public split: fit before the test window, then trade it.

### Crypto majors — `crypto-majors`

2023-01-01 to 2025-12-31 (1096 sessions) · fee 0.1% per side · BTCUSDT, ETHUSDT, BNBUSDT, EOSUSDT, BCCUSDT, NEOUSDT, ADAUSDT, LTCUSDT, XRPUSDT, ONTUSDT

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Minimum variance](../submissions/minimum-variance/) | baseline | 1.64 | 597.2% | 90.9% | -33.3% | 2.6× | 0.70 | 43.1% (t=3.8) | +0.86 (p<0.001) | 1.00 | 1 |
| 2 | [Decision Transformer](../submissions/decision-transformer/) | rl | 1.25 ± 0.20 | 410.4% | 68.9% | -33.9% | 9.1× | 0.73 | 30.9% (t=2.1) | +0.59 (p=0.002) | 0.89 | 5 |
| 3 | [CQL](../submissions/cql/) | rl | 1.21 ± 0.09 | 297.8% | 58.1% | -34.1% | 11.2× | 0.73 | 23.3% (t=2.2) | +0.44 (p=0.022) | 0.82 | 5 |
| 4 | [Inverse volatility](../submissions/inverse-volatility/) | baseline | 0.88 | 178.7% | 40.7% | -46.8% | 2.5× | 0.97 | 6.7% (t=1.4) | +0.10 (p=0.089) | 0.94 | 1 |
| 5 | [Behaviour cloning](../submissions/bc/) | rl | 0.85 ± 0.20 | 173.0% | 38.2% | -45.2% | 28.7× | 0.91 | 5.7% (t=0.5) | +0.09 (p=0.140) | 0.62 | 5 |
| 6 | [Momentum (top 3)](../submissions/momentum/) | baseline | 0.84 | 162.0% | 37.8% | -47.9% | 5.3× | 0.89 | 7.8% (t=0.6) | +0.06 (p=0.401) | 0.93 | 1 |
| 7 | **1/N buy and hold** ◆ | baseline | 0.78 | 134.0% | 32.7% | -44.5% | 0.3× | 1.00 | 0.0% | – | 0.91 | – |
| 8 | [1/N monthly rebalance](../submissions/equal-weight-monthly/) | baseline | 0.72 | 111.7% | 28.4% | -51.7% | 1.5× | 1.03 | -3.0% (t=-0.6) | -0.06 (p=0.753) | 0.89 | 1 |
| 9 | [PPO (tuned)](../submissions/ppo-tuned/) | rl | 0.71 ± 0.22 | 110.3% | 26.9% | -49.3% | 146.1× | 0.83 | -0.5% (t=-0.2) | -0.04 (p=0.621) | 0.43 | 5 |
| 10 | [IQL](../submissions/iql/) | rl | 0.71 ± 0.05 | 105.3% | 27.0% | -46.5% | 16.1× | 0.96 | -3.4% (t=-0.7) | -0.07 (p=0.841) | 0.51 | 5 |
| 11 | [A2C](../submissions/a2c/) | rl | 0.70 ± 0.03 | 102.4% | 26.4% | -45.6% | 15.9× | 0.91 | -3.3% (t=-0.7) | -0.07 (p=0.822) | 0.89 | 5 |
| 12 | [TD3](../submissions/td3/) | rl | 0.66 ± 0.25 | 105.7% | 25.1% | -54.4% | 216.5× | 0.89 | -2.1% (t=-0.2) | -0.08 (p=0.657) | 0.89 | 5 |
| 13 | [PPO](../submissions/ppo/) | rl | 0.66 ± 0.06 | 89.2% | 23.6% | -54.1% | 145.5× | 0.91 | -4.3% (t=-0.6) | -0.10 (p=0.778) | 0.88 | 5 |
| 14 | [CVaR-PPO](../submissions/cvar-ppo/) | rl | 0.55 ± 0.13 | 60.7% | 16.7% | -48.8% | 76.8× | 0.91 | -11.3% (t=-2.0) | -0.22 (p=0.998) | 0.41 | 5 |
| 15 | [DDPG](../submissions/ddpg/) | rl | 0.53 ± 0.17 | 53.6% | 14.6% | -53.8% | 214.7× | 0.85 | -9.9% (t=-0.8) | -0.22 (p=0.920) | 0.83 | 5 |
| 16 | [SAC](../submissions/sac/) | rl | 0.44 ± 0.20 | 37.7% | 10.0% | -59.1% | 326.4× | 0.84 | -11.6% (t=-0.7) | -0.27 (p=0.899) | 0.81 | 5 |
| 17 | [Trend following (200d SMA)](../submissions/trend-following/) | baseline | 0.10 | -13.5% | -4.7% | -50.6% | 3.3× | 0.61 | -23.6% (t=-1.9) | -0.68 (p=0.971) | 0.57 | 1 |
| 18 | [SAC (tuned)](../submissions/sac-tuned/) | rl | 0.07 ± 0.49 | -11.5% | -9.6% | -67.6% | 322.8× | 0.80 | -33.5% (t=-1.8) | -0.72 (p=1.000) | 0.09 | 5 |
| 19 | [LSTM forecast](../submissions/lstm-forecast/) | forecast | -0.32 ± 0.25 | -58.2% | -26.6% | -73.3% | 246.7× | 0.58 | -44.1% (t=-1.9) | -1.13 (p=0.996) | 0.27 | 5 |
| 20 | [Cash](../submissions/cash/) | baseline | – | 0.0% | 0.0% | 0.0% | 0.0× | 0.00 | 0.0% | – | – | 1 |

### US multi-asset allocation — `us-multi-asset`

2018-01-02 to 2025-12-31 (2011 sessions) · fee 0.05% per side · SPY, QQQ, IWM, EFA, EEM, TLT, IEF, LQD, GLD, VNQ

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Window Utility](../submissions/crra-window/) | other | 0.85 | 118.8% | 10.3% | -26.6% | 1.0× | 0.90 | 2.2% (t=1.4) | +0.12 (p=0.179) | 0.75 | 1 |
| 2 | [Breadth Budget](../submissions/breadth-budget/) | other | 0.74 | 64.8% | 6.5% | -19.2% | 2.5× | 0.65 | 0.6% (t=0.6) | +0.01 (p=0.462) | 0.98 | 1 |
| 3 | **1/N buy and hold** ◆ | baseline | 0.73 | 96.8% | 8.9% | -26.6% | 0.1× | 1.00 | 0.0% | – | 0.98 | – |
| 4 | [Momentum (top 3)](../submissions/momentum/) | baseline | 0.72 | 112.1% | 9.9% | -23.7% | 5.0× | 0.87 | 2.4% (t=0.7) | -0.01 (p=0.506) | 0.98 | 1 |
| 5 | [1/N monthly rebalance](../submissions/equal-weight-monthly/) | baseline | 0.69 | 84.7% | 8.0% | -25.8% | 0.4× | 0.95 | -0.4% (t=-0.8) | -0.04 (p=0.827) | 0.97 | 1 |
| 6 | [IQL](../submissions/iql/) | rl | 0.68 ± 0.07 | 69.8% | 6.8% | -23.3% | 12.3× | 0.79 | -0.2% (t=-0.2) | -0.04 (p=0.714) | 0.77 | 5 |
| 7 | [A2C](../submissions/a2c/) | rl | 0.66 ± 0.02 | 72.8% | 7.1% | -23.8% | 7.2× | 0.87 | -0.6% (t=-1.2) | -0.06 (p=0.940) | 0.97 | 5 |
| 8 | [Inverse volatility](../submissions/inverse-volatility/) | baseline | 0.66 | 59.4% | 6.0% | -24.2% | 1.1× | 0.72 | -0.4% (t=-0.4) | -0.07 (p=0.777) | 0.97 | 1 |
| 9 | [Behaviour cloning](../submissions/bc/) | rl | 0.61 ± 0.18 | 71.3% | 6.7% | -24.9% | 15.3× | 0.77 | 0.0% (t=0.0) | -0.02 (p=0.600) | 0.79 | 5 |
| 10 | [LSTM forecast](../submissions/lstm-forecast/) | forecast | 0.60 ± 0.08 | 90.4% | 8.4% | -30.7% | 34.9× | 1.09 | -1.0% (t=-0.6) | -0.10 (p=0.868) | 0.96 | 5 |
| 11 | [PPO](../submissions/ppo/) | rl | 0.60 ± 0.01 | 64.9% | 6.5% | -24.2% | 24.1× | 0.89 | -1.3% (t=-2.3) | -0.12 (p=0.999) | 0.95 | 5 |
| 12 | [CVaR-PPO](../submissions/cvar-ppo/) | rl | 0.59 ± 0.02 | 61.3% | 6.2% | -24.0% | 23.8× | 0.87 | -1.5% (t=-2.7) | -0.14 (p=0.999) | 0.68 | 5 |
| 13 | [SAC (tuned)](../submissions/sac-tuned/) | rl | 0.58 ± 0.06 | 62.5% | 6.3% | -25.2% | 22.7× | 0.88 | -1.4% (t=-1.9) | -0.14 (p=0.995) | 0.58 | 5 |
| 14 | [PPO (tuned)](../submissions/ppo-tuned/) | rl | 0.58 ± 0.01 | 60.5% | 6.1% | -24.4% | 23.6× | 0.88 | -1.6% (t=-2.9) | -0.15 (p=1.000) | 0.57 | 5 |
| 15 | [Trend following (200d SMA)](../submissions/trend-following/) | baseline | 0.57 | 39.1% | 4.2% | -15.6% | 2.4× | 0.49 | -0.1% (t=-0.1) | -0.16 (p=0.774) | 0.94 | 1 |
| 16 | [Minimum variance](../submissions/minimum-variance/) | baseline | 0.54 | 29.9% | 3.3% | -21.4% | 1.0× | 0.34 | 0.3% (t=0.2) | -0.19 (p=0.771) | 0.93 | 1 |
| 17 | [Decision Transformer](../submissions/decision-transformer/) | rl | 0.52 ± 0.32 | 75.8% | 6.3% | -29.9% | 6.3× | 0.81 | -0.4% (t=-0.2) | -0.07 (p=0.803) | 0.75 | 5 |
| 18 | [SAC](../submissions/sac/) | rl | 0.52 ± 0.15 | 54.2% | 5.5% | -27.2% | 45.9× | 0.88 | -2.1% (t=-2.1) | -0.20 (p=1.000) | 0.93 | 5 |
| 19 | [CQL](../submissions/cql/) | rl | 0.48 ± 0.19 | 35.3% | 3.7% | -22.1% | 6.9× | 0.40 | 0.2% (t=0.1) | -0.18 (p=0.773) | 0.64 | 5 |
| 20 | [TD3](../submissions/td3/) | rl | 0.27 ± 0.06 | 24.5% | 2.8% | -30.2% | 148.9× | 0.89 | -4.6% (t=-2.0) | -0.43 (p=1.000) | 0.80 | 5 |
| 21 | [DDPG](../submissions/ddpg/) | rl | 0.21 ± 0.19 | 19.3% | 2.0% | -32.1% | 155.4× | 0.92 | -5.6% (t=-2.8) | -0.50 (p=1.000) | 0.74 | 5 |
| 22 | [Cash](../submissions/cash/) | baseline | – | 0.0% | 0.0% | 0.0% | 0.0× | 0.00 | 0.0% | – | – | 1 |

### US sector rotation — `us-sectors`

2018-01-02 to 2025-12-31 (2011 sessions) · fee 0.05% per side · XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [1/N monthly rebalance](../submissions/equal-weight-monthly/) | baseline | 0.69 | 140.9% | 11.6% | -36.7% | 0.4× | 1.00 | 0.2% (t=0.3) | +0.01 (p=0.449) | 0.97 | 1 |
| 2 | **1/N buy and hold** ◆ | baseline | 0.68 | 138.5% | 11.5% | -35.5% | 0.1× | 1.00 | 0.0% | – | 0.97 | – |
| 3 | [A2C](../submissions/a2c/) | rl | 0.67 ± 0.01 | 119.0% | 10.3% | -34.3% | 10.0× | 0.91 | -0.2% (t=-0.3) | -0.01 (p=0.650) | 0.97 | 5 |
| 4 | [Inverse volatility](../submissions/inverse-volatility/) | baseline | 0.67 | 126.9% | 10.8% | -35.7% | 0.8× | 0.96 | -0.2% (t=-0.3) | -0.02 (p=0.664) | 0.97 | 1 |
| 5 | [Momentum (top 3)](../submissions/momentum/) | baseline | 0.67 | 142.2% | 11.7% | -31.6% | 5.7× | 0.97 | 0.8% (t=0.3) | -0.02 (p=0.522) | 0.97 | 1 |
| 6 | [Breadth Budget](../submissions/breadth-budget/) | other | 0.65 | 97.0% | 8.9% | -26.0% | 2.5× | 0.76 | -0.0% (t=-0.0) | -0.03 (p=0.611) | 0.96 | 1 |
| 7 | [IQL](../submissions/iql/) | rl | 0.65 ± 0.02 | 110.5% | 9.8% | -32.0% | 12.8× | 0.87 | -0.3% (t=-0.3) | -0.03 (p=0.701) | 0.74 | 5 |
| 8 | [SAC (tuned)](../submissions/sac-tuned/) | rl | 0.65 ± 0.03 | 110.8% | 9.8% | -33.6% | 15.0× | 0.89 | -0.5% (t=-0.7) | -0.04 (p=0.823) | 0.64 | 5 |
| 9 | [Behaviour cloning](../submissions/bc/) | rl | 0.64 ± 0.18 | 117.2% | 9.9% | -32.8% | 15.4× | 0.85 | 0.2% (t=0.2) | -0.01 (p=0.545) | 0.76 | 5 |
| 10 | [CVaR-PPO](../submissions/cvar-ppo/) | rl | 0.64 ± 0.03 | 108.7% | 9.6% | -33.9% | 23.1× | 0.90 | -0.7% (t=-1.1) | -0.05 (p=0.904) | 0.72 | 5 |
| 11 | [PPO (tuned)](../submissions/ppo-tuned/) | rl | 0.62 ± 0.03 | 104.1% | 9.3% | -34.2% | 28.1× | 0.90 | -1.0% (t=-1.4) | -0.07 (p=0.958) | 0.61 | 5 |
| 12 | [PPO](../submissions/ppo/) | rl | 0.61 ± 0.06 | 101.4% | 9.1% | -33.7% | 28.8× | 0.90 | -1.2% (t=-1.5) | -0.08 (p=0.979) | 0.95 | 5 |
| 13 | [LSTM forecast](../submissions/lstm-forecast/) | forecast | 0.60 ± 0.04 | 111.4% | 9.8% | -38.9% | 41.2× | 0.95 | -0.9% (t=-0.5) | -0.07 (p=0.827) | 0.96 | 5 |
| 14 | [CQL](../submissions/cql/) | rl | 0.60 ± 0.04 | 94.8% | 8.7% | -31.9% | 7.0× | 0.82 | -0.7% (t=-0.4) | -0.07 (p=0.788) | 0.70 | 5 |
| 15 | [Trend following (200d SMA)](../submissions/trend-following/) | baseline | 0.59 | 59.0% | 6.0% | -17.4% | 2.5× | 0.51 | -0.0% (t=-0.0) | -0.10 (p=0.695) | 0.95 | 1 |
| 16 | [Decision Transformer](../submissions/decision-transformer/) | rl | 0.55 ± 0.19 | 131.0% | 9.9% | -36.2% | 3.7× | 0.87 | 0.8% (t=0.2) | +0.01 (p=0.435) | 0.78 | 5 |
| 17 | [Minimum variance](../submissions/minimum-variance/) | baseline | 0.55 | 80.2% | 7.7% | -32.9% | 1.6× | 0.76 | -1.0% (t=-0.4) | -0.13 (p=0.820) | 0.94 | 1 |
| 18 | [SAC](../submissions/sac/) | rl | 0.52 ± 0.12 | 83.5% | 7.8% | -33.2% | 74.3× | 0.90 | -2.3% (t=-1.3) | -0.15 (p=0.987) | 0.93 | 5 |
| 19 | [DDPG](../submissions/ddpg/) | rl | 0.31 ± 0.14 | 41.7% | 4.2% | -39.5% | 134.6× | 0.97 | -6.2% (t=-2.7) | -0.36 (p=1.000) | 0.82 | 5 |
| 20 | [TD3](../submissions/td3/) | rl | 0.31 ± 0.16 | 39.7% | 4.0% | -40.4% | 120.9× | 0.94 | -6.2% (t=-2.7) | -0.37 (p=1.000) | 0.81 | 5 |
| 21 | [Cash](../submissions/cash/) | baseline | – | 0.0% | 0.0% | 0.0% | 0.0× | 0.00 | 0.0% | – | – | 1 |

### Re-evaluation: Wang & Zhang (2021) setup — `paper-2021`

2019-01-02 to 2020-12-31 (505 sessions) · fee 0.1% per side · AAPL, MSFT, AMZN, BRK-B, JPM, JNJ, UNH, HD, PG, NVDA, DIS, BAC, CMCSA, XOM, VZ, T, ADBE, PFE, CSCO, INTC

*Survivorship-biased universe (chosen in hindsight): this re-tests a published setup with this benchmark's execution model and is not a ranking.*

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| – | [Momentum (top 3)](../submissions/momentum/) | baseline | 1.31 | 121.1% | 48.6% | -30.4% | 6.7× | 1.19 | 10.5% (t=1.0) | +0.20 (p=0.240) | 0.96 | 1 |
| – | **1/N buy and hold** ◆ | baseline | 1.11 | 68.9% | 29.9% | -29.4% | 0.5× | 1.00 | 0.0% | – | 0.94 | – |
| – | [1/N monthly rebalance](../submissions/equal-weight-monthly/) | baseline | 1.04 | 60.6% | 26.7% | -29.5% | 1.0× | 0.96 | -1.5% (t=-0.6) | -0.07 (p=0.777) | 0.93 | 1 |
| – | [A2C](../submissions/a2c/) | rl | 1.03 ± 0.01 | 56.7% | 25.1% | -28.2% | 9.2× | 0.92 | -1.8% (t=-0.8) | -0.08 (p=0.825) | 0.92 | 5 |
| – | [Inverse volatility](../submissions/inverse-volatility/) | baseline | 1.01 | 55.1% | 24.5% | -28.9% | 1.7× | 0.91 | -2.1% (t=-0.8) | -0.10 (p=0.843) | 0.92 | 1 |
| – | [PPO](../submissions/ppo/) | rl | 0.98 ± 0.04 | 53.6% | 23.9% | -28.1% | 22.5× | 0.92 | -2.9% (t=-1.2) | -0.13 (p=0.898) | 0.91 | 5 |
| – | [Minimum variance](../submissions/minimum-variance/) | baseline | 0.81 | 33.7% | 15.6% | -25.8% | 2.7× | 0.70 | -4.2% (t=-0.7) | -0.31 (p=0.850) | 0.87 | 1 |
| – | [LSTM forecast](../submissions/lstm-forecast/) | forecast | 0.75 ± 0.29 | 39.7% | 17.9% | -26.5% | 79.1× | 0.81 | -4.4% (t=-0.5) | -0.27 (p=0.831) | 0.88 | 5 |
| – | [Trend following (200d SMA)](../submissions/trend-following/) | baseline | 0.74 | 23.9% | 11.3% | -20.1% | 2.6× | 0.58 | -5.2% (t=-1.5) | -0.38 (p=0.960) | 0.85 | 1 |
| – | [DDPG](../submissions/ddpg/) | rl | 0.70 ± 0.17 | 35.3% | 16.2% | -29.3% | 98.7× | 0.95 | -9.9% (t=-2.2) | -0.40 (p=0.985) | 0.84 | 5 |
| – | [TD3](../submissions/td3/) | rl | 0.70 ± 0.21 | 34.2% | 15.7% | -29.3% | 102.4× | 0.91 | -9.4% (t=-1.7) | -0.40 (p=0.977) | 0.84 | 5 |
| – | [SAC](../submissions/sac/) | rl | 0.66 ± 0.26 | 33.0% | 15.1% | -30.2% | 122.8× | 0.95 | -10.8% (t=-2.2) | -0.43 (p=0.998) | 0.83 | 5 |
| – | [Cash](../submissions/cash/) | baseline | – | 0.0% | 0.0% | 0.0% | 0.0× | 0.00 | 0.0% | – | – | 1 |

## Live track

Policies frozen, then published at the date shown and scored on the sessions after it; they cannot have been tuned on the results.

### Crypto majors (published 2026-10-14) — `crypto-majors`

2026-10-15 to 2027-01-01 (79 sessions) · fee 0.1% per side · BTCUSDT, ETHUSDT, BNBUSDT, EOSUSDT, BCCUSDT, NEOUSDT, ADAUSDT, LTCUSDT, XRPUSDT, ONTUSDT

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [LSTM forecast](../submissions/lstm-forecast/) | forecast | -2.85 ± 0.26 | -28.4% | -78.5% | -34.9% | 275.0× | 0.67 | 14.7% (t=0.3) | +1.05 (p=0.146) | 0.05 | 3 |
| 2 | [Minimum variance](../submissions/minimum-variance/) | baseline | -3.62 | -40.0% | -90.6% | -46.3% | 6.6× | 0.97 | 7.9% (t=0.2) | +0.34 (p=0.306) | 0.03 | 1 |
| 3 | [SAC](../submissions/sac/) | rl | -3.77 ± 0.38 | -36.4% | -87.6% | -40.8% | 173.2× | 0.80 | -8.5% (t=-0.2) | -0.05 (p=0.531) | 0.02 | 3 |
| 4 | [Inverse volatility](../submissions/inverse-volatility/) | baseline | -3.91 | -41.3% | -91.5% | -46.5% | 5.8× | 0.99 | 2.6% (t=0.4) | +0.05 (p=0.308) | 0.02 | 1 |
| 5 | [1/N monthly rebalance](../submissions/equal-weight-monthly/) | baseline | -3.95 | -41.9% | -91.8% | -46.6% | 5.0× | 1.00 | 0.6% (t=0.4) | +0.01 (p=0.345) | 0.02 | 1 |
| 6 | **1/N buy and hold** ◆ | baseline | -3.96 | -41.9% | -91.9% | -46.7% | 4.6× | 1.00 | 0.0% | – | 0.02 | – |
| 7 | [A2C](../submissions/a2c/) | rl | -3.96 ± 0.09 | -36.8% | -87.9% | -41.3% | 19.6× | 0.85 | -0.6% (t=-0.1) | -0.01 (p=0.571) | 0.02 | 3 |
| 8 | [PPO](../submissions/ppo/) | rl | -3.97 ± 0.09 | -38.9% | -89.7% | -43.1% | 62.1× | 0.91 | -1.2% (t=-0.3) | -0.02 (p=0.567) | 0.02 | 3 |
| 9 | [Trend following (200d SMA)](../submissions/trend-following/) | baseline | -4.03 | -16.4% | -56.3% | -18.7% | 6.6× | 0.21 | -31.9% (t=-1.4) | -0.07 (p=0.515) | 0.01 | 1 |
| 10 | [TD3](../submissions/td3/) | rl | -4.20 ± 0.20 | -40.8% | -91.0% | -44.8% | 163.5× | 0.90 | -16.6% (t=-0.9) | -0.29 (p=0.900) | 0.01 | 3 |
| 11 | [DDPG](../submissions/ddpg/) | rl | -4.41 ± 0.74 | -42.9% | -92.2% | -46.3% | 178.2× | 0.91 | -32.2% (t=-1.1) | -0.54 (p=0.905) | 0.01 | 3 |
| 12 | [Momentum (top 3)](../submissions/momentum/) | baseline | -4.46 | -38.7% | -89.6% | -42.8% | 12.4× | 0.78 | -32.4% (t=-1.1) | -0.50 (p=0.780) | 0.01 | 1 |
| 13 | [Cash](../submissions/cash/) | baseline | – | 0.0% | 0.0% | 0.0% | 0.0× | 0.00 | 0.0% | – | – | 1 |

### Crypto majors (published 2026-10-16) — `crypto-majors`

2026-10-17 to 2027-01-01 (77 sessions) · fee 0.1% per side · BTCUSDT, ETHUSDT, BNBUSDT, EOSUSDT, BCCUSDT, NEOUSDT, ADAUSDT, LTCUSDT, XRPUSDT, ONTUSDT

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [PPO (tuned)](../submissions/ppo-tuned/) | rl | -3.79 ± 0.38 | -37.0% | -88.7% | -42.1% | 75.6× | 0.89 | 6.3% (t=-0.1) | +0.13 (p=0.164) | 0.00 | 3 |
| 2 | **1/N buy and hold** ◆ | benchmark | -3.95 | -41.5% | -92.1% | -46.7% | – | – | – | – | – | – |
| 3 | [SAC (tuned)](../submissions/sac-tuned/) | rl | -3.98 ± 0.36 | -40.6% | -91.3% | -44.7% | 247.1× | 0.93 | -10.2% (t=-0.2) | -0.11 (p=0.598) | 0.00 | 3 |

### Crypto majors (published 2026-11-02) — `crypto-majors`

2026-11-03 to 2027-01-01 (60 sessions) · fee 0.1% per side · BTCUSDT, ETHUSDT, BNBUSDT, EOSUSDT, BCCUSDT, NEOUSDT, ADAUSDT, LTCUSDT, XRPUSDT, ONTUSDT

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Decision Transformer](../submissions/decision-transformer/) | rl | -3.36 ± 0.39 | -15.4% | -53.5% | -19.3% | 13.6× | 0.43 | 1.9% (t=0.4) | +0.15 (p=0.393) | 0.00 | 3 |
| 2 | **1/N buy and hold** ◆ | benchmark | -3.73 | -34.9% | -92.7% | -42.0% | – | – | – | – | – | – |
| 3 | [CVaR-PPO](../submissions/cvar-ppo/) | rl | -3.77 ± 0.03 | -32.1% | -90.5% | -38.6% | 58.6× | 0.90 | -2.6% (t=-0.5) | -0.04 (p=0.673) | 0.00 | 3 |
| 4 | [IQL](../submissions/iql/) | rl | -3.78 ± 0.15 | -34.3% | -92.2% | -41.0% | 25.4× | 0.97 | -3.9% (t=0.1) | -0.06 (p=0.669) | 0.00 | 3 |
| 5 | [CQL](../submissions/cql/) | rl | -3.85 ± 0.02 | -37.8% | -94.4% | -45.8% | 8.7× | 0.97 | -30.8% (t=-0.5) | -0.12 (p=0.536) | 0.00 | 3 |
| 6 | [Behaviour cloning](../submissions/bc/) | rl | -4.40 ± 0.69 | -30.8% | -88.3% | -34.5% | 27.7× | 0.72 | -39.4% (t=-1.6) | -0.78 (p=0.978) | 0.00 | 3 |

### US multi-asset allocation (published 2026-10-14) — `us-multi-asset`

2026-10-15 to 2026-12-31 (54 sessions) · fee 0.05% per side · SPY, QQQ, IWM, EFA, EEM, TLT, IEF, LQD, GLD, VNQ

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Minimum variance](../submissions/minimum-variance/) | baseline | -0.26 | -0.4% | -1.7% | -1.9% | 5.4× | 0.00 | -1.5% (t=-0.1) | +1.05 (p=0.382) | 0.45 | 1 |
| 2 | [Trend following (200d SMA)](../submissions/trend-following/) | baseline | -0.87 | -1.8% | -8.3% | -5.0% | 4.7× | 0.59 | 3.1% (t=0.5) | +0.44 (p=0.288) | 0.34 | 1 |
| 3 | [TD3](../submissions/td3/) | rl | -0.94 ± 0.59 | -2.9% | -12.9% | -7.1% | 142.7× | 0.90 | 4.5% (t=0.4) | +0.38 (p=0.246) | 0.34 | 3 |
| 4 | [Momentum (top 3)](../submissions/momentum/) | baseline | -1.11 | -7.4% | -30.3% | -13.4% | 7.9× | 1.85 | 3.4% (t=0.2) | +0.20 (p=0.399) | 0.31 | 1 |
| 5 | [DDPG](../submissions/ddpg/) | rl | -1.11 ± 0.52 | -4.9% | -20.6% | -9.2% | 154.7× | 1.15 | -0.1% (t=0.0) | +0.03 (p=0.485) | 0.28 | 3 |
| 6 | [Inverse volatility](../submissions/inverse-volatility/) | baseline | -1.14 | -2.7% | -11.9% | -5.5% | 6.0× | 0.70 | 1.3% (t=0.3) | +0.16 (p=0.385) | 0.30 | 1 |
| 7 | [SAC](../submissions/sac/) | rl | -1.16 ± 0.02 | -3.9% | -17.1% | -7.1% | 55.4× | 1.02 | 1.9% (t=0.5) | +0.14 (p=0.268) | 0.30 | 3 |
| 8 | [1/N monthly rebalance](../submissions/equal-weight-monthly/) | baseline | -1.31 | -4.3% | -18.5% | -7.4% | 4.8× | 1.01 | 0.0% (t=0.0) | +0.00 (p=0.473) | 0.28 | 1 |
| 9 | **1/N buy and hold** ◆ | baseline | -1.31 | -4.2% | -18.3% | -7.3% | 4.7× | 1.00 | 0.0% | – | 0.28 | – |
| 10 | [PPO](../submissions/ppo/) | rl | -1.39 ± 0.12 | -4.1% | -17.8% | -6.8% | 27.4× | 0.91 | -1.2% (t=-0.9) | -0.09 (p=0.847) | 0.26 | 3 |
| 11 | [A2C](../submissions/a2c/) | rl | -1.39 ± 0.11 | -4.2% | -18.2% | -6.7% | 17.4× | 0.94 | -1.2% (t=-0.6) | -0.09 (p=0.812) | 0.26 | 3 |
| 12 | [LSTM forecast](../submissions/lstm-forecast/) | forecast | -1.76 ± 0.54 | -6.9% | -28.3% | -9.7% | 47.9× | 1.20 | -9.2% (t=-0.8) | -0.49 (p=0.924) | 0.21 | 3 |
| 13 | [Cash](../submissions/cash/) | baseline | – | 0.0% | 0.0% | 0.0% | 0.0× | 0.00 | 0.0% | – | – | 1 |

### US multi-asset allocation (published 2026-10-16) — `us-multi-asset`

2026-10-19 to 2026-12-31 (52 sessions) · fee 0.05% per side · SPY, QQQ, IWM, EFA, EEM, TLT, IEF, LQD, GLD, VNQ

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | -1.37 | -4.3% | -19.3% | -7.3% | – | – | – | – | – | – |
| 2 | [PPO (tuned)](../submissions/ppo-tuned/) | rl | -1.38 ± 0.09 | -4.0% | -18.1% | -6.8% | 29.2× | 0.93 | -0.1% (t=-0.1) | -0.01 (p=0.514) | 0.02 | 3 |
| 3 | [SAC (tuned)](../submissions/sac-tuned/) | rl | -1.52 ± 0.16 | -4.3% | -19.3% | -6.7% | 27.2× | 0.91 | -2.0% (t=-1.3) | -0.14 (p=0.989) | 0.02 | 3 |

### US multi-asset allocation (published 2026-11-02) — `us-multi-asset`

2026-11-03 to 2026-12-31 (41 sessions) · fee 0.05% per side · SPY, QQQ, IWM, EFA, EEM, TLT, IEF, LQD, GLD, VNQ

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Decision Transformer](../submissions/decision-transformer/) | rl | -1.17 ± 0.28 | -2.6% | -15.0% | -5.5% | 13.7× | 0.78 | 2.4% (t=0.4) | +0.20 (p=0.270) | 0.05 | 3 |
| 2 | [CQL](../submissions/cql/) | rl | -1.31 ± 0.14 | -4.1% | -22.6% | -8.0% | 14.7× | 1.11 | 1.7% (t=0.2) | +0.10 (p=0.349) | 0.05 | 3 |
| 3 | [IQL](../submissions/iql/) | rl | -1.40 ± 0.12 | -3.7% | -20.5% | -6.9% | 15.7× | 0.95 | 0.2% (t=0.1) | +0.01 (p=0.492) | 0.04 | 3 |
| 4 | **1/N buy and hold** ◆ | benchmark | -1.41 | -3.9% | -21.7% | -7.4% | – | – | – | – | – | – |
| 5 | [CVaR-PPO](../submissions/cvar-ppo/) | rl | -1.44 ± 0.01 | -3.5% | -19.9% | -6.7% | 29.5× | 0.89 | -0.4% (t=-0.3) | -0.03 (p=0.681) | 0.04 | 3 |
| 6 | [Behaviour cloning](../submissions/bc/) | rl | -1.45 ± 0.19 | -3.3% | -18.6% | -5.9% | 22.6× | 0.83 | -0.6% (t=0.2) | -0.04 (p=0.572) | 0.04 | 3 |

### US multi-asset allocation (published 2026-12-23) — `us-multi-asset`

2026-12-24 to 2026-12-31 (5 sessions) · fee 0.05% per side · SPY, QQQ, IWM, EFA, EEM, TLT, IEF, LQD, GLD, VNQ

*Fewer than 20 sessions: ranked by return; annualised, regression and inferential statistics are not shown yet.*

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Breadth Budget](../submissions/breadth-budget/) | other | – | -1.5% | – | -1.7% | – | – | – | – | – | 1 |
| 2 | **1/N buy and hold** ◆ | benchmark | – | -1.9% | – | -2.1% | – | – | – | – | – | – |

### US multi-asset allocation (published 2026-12-30) — `us-multi-asset`

2026-12-31 to 2026-12-31 (1 sessions) · fee 0.05% per side · SPY, QQQ, IWM, EFA, EEM, TLT, IEF, LQD, GLD, VNQ

*Fewer than 20 sessions: ranked by return; annualised, regression and inferential statistics are not shown yet.*

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Window Utility](../submissions/crra-window/) | other | – | -0.6% | – | -0.6% | – | – | – | – | – | 1 |
| 2 | **1/N buy and hold** ◆ | benchmark | – | -0.6% | – | -0.6% | – | – | – | – | – | – |

### US sector rotation (published 2026-10-14) — `us-sectors`

2026-10-15 to 2026-12-31 (54 sessions) · fee 0.05% per side · XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [DDPG](../submissions/ddpg/) | rl | 0.17 ± 0.59 | 0.4% | 2.3% | -8.6% | 154.9× | 1.00 | 8.3% (t=0.5) | +0.49 (p=0.213) | 0.54 | 3 |
| 2 | [Inverse volatility](../submissions/inverse-volatility/) | baseline | -0.11 | -0.7% | -3.2% | -8.0% | 5.8× | 0.99 | 2.8% (t=0.9) | +0.17 (p=0.186) | 0.48 | 1 |
| 3 | [SAC](../submissions/sac/) | rl | -0.17 ± 0.67 | -0.7% | -2.8% | -6.9% | 110.6× | 0.88 | 2.2% (t=0.0) | +0.15 (p=0.348) | 0.48 | 3 |
| 4 | **1/N buy and hold** ◆ | baseline | -0.28 | -1.3% | -5.9% | -8.2% | 4.7× | 1.00 | 0.0% | – | 0.45 | – |
| 5 | [1/N monthly rebalance](../submissions/equal-weight-monthly/) | baseline | -0.28 | -1.3% | -6.0% | -8.3% | 4.9× | 1.01 | -0.0% (t=-0.0) | -0.00 (p=0.494) | 0.45 | 1 |
| 6 | [PPO](../submissions/ppo/) | rl | -0.32 ± 0.18 | -1.3% | -5.8% | -7.4% | 26.8× | 0.90 | -0.7% (t=-0.1) | -0.04 (p=0.668) | 0.44 | 3 |
| 7 | [A2C](../submissions/a2c/) | rl | -0.33 ± 0.07 | -1.3% | -5.9% | -7.5% | 13.1× | 0.91 | -0.7% (t=-0.3) | -0.05 (p=0.710) | 0.44 | 3 |
| 8 | [LSTM forecast](../submissions/lstm-forecast/) | forecast | -0.45 ± 0.56 | -2.2% | -9.6% | -9.0% | 77.8× | 1.02 | -4.0% (t=0.0) | -0.21 (p=0.651) | 0.41 | 3 |
| 9 | [Minimum variance](../submissions/minimum-variance/) | baseline | -0.68 | -2.4% | -10.8% | -8.4% | 5.6× | 0.88 | -6.1% (t=-0.8) | -0.39 (p=0.804) | 0.38 | 1 |
| 10 | [TD3](../submissions/td3/) | rl | -0.94 ± 0.68 | -3.3% | -14.4% | -8.5% | 111.9× | 0.87 | -10.4% (t=-0.8) | -0.68 (p=0.885) | 0.33 | 3 |
| 11 | [Trend following (200d SMA)](../submissions/trend-following/) | baseline | -0.99 | -2.7% | -12.2% | -6.5% | 4.3× | 0.72 | -8.9% (t=-1.4) | -0.71 (p=0.910) | 0.32 | 1 |
| 12 | [Momentum (top 3)](../submissions/momentum/) | baseline | -1.46 | -7.2% | -29.4% | -15.1% | 8.0× | 1.15 | -26.9% (t=-1.2) | -1.18 (p=0.874) | 0.25 | 1 |
| 13 | [Cash](../submissions/cash/) | baseline | – | 0.0% | 0.0% | 0.0% | 0.0× | 0.00 | 0.0% | – | – | 1 |

### US sector rotation (published 2026-10-16) — `us-sectors`

2026-10-19 to 2026-12-31 (52 sessions) · fee 0.05% per side · XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [SAC (tuned)](../submissions/sac-tuned/) | rl | -0.36 ± 0.07 | -1.4% | -6.5% | -7.3% | 21.1× | 0.91 | 0.5% (t=0.4) | +0.03 (p=0.352) | 0.05 | 3 |
| 2 | **1/N buy and hold** ◆ | benchmark | -0.39 | -1.7% | -7.8% | -8.2% | – | – | – | – | – | – |
| 3 | [PPO (tuned)](../submissions/ppo-tuned/) | rl | -0.44 ± 0.03 | -1.6% | -7.6% | -7.5% | 29.8× | 0.91 | -0.7% (t=-0.3) | -0.04 (p=0.676) | 0.05 | 3 |

### US sector rotation (published 2026-11-02) — `us-sectors`

2026-11-03 to 2026-12-31 (41 sessions) · fee 0.05% per side · XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [IQL](../submissions/iql/) | rl | -1.06 ± 0.12 | -3.0% | -16.8% | -7.3% | 24.0× | 0.85 | 0.4% (t=-0.0) | +0.03 (p=0.451) | 0.05 | 3 |
| 2 | [CVaR-PPO](../submissions/cvar-ppo/) | rl | -1.08 ± 0.06 | -3.1% | -17.7% | -7.3% | 30.7× | 0.89 | 0.5% (t=0.2) | +0.03 (p=0.402) | 0.05 | 3 |
| 3 | **1/N buy and hold** ◆ | benchmark | -1.11 | -3.6% | -20.1% | -8.3% | – | – | – | – | – | – |
| 4 | [Behaviour cloning](../submissions/bc/) | rl | -1.28 ± 0.10 | -3.7% | -20.7% | -7.7% | 24.4× | 0.89 | -3.3% (t=-0.5) | -0.19 (p=0.756) | 0.04 | 3 |
| 5 | [CQL](../submissions/cql/) | rl | -1.34 ± 0.42 | -3.6% | -19.8% | -6.4% | 16.9× | 0.74 | -5.7% (t=-0.4) | -0.30 (p=0.637) | 0.04 | 3 |
| 6 | [Decision Transformer](../submissions/decision-transformer/) | rl | -1.49 ± 0.72 | -1.3% | -7.4% | -3.1% | 8.1× | 0.35 | -0.2% (t=-0.4) | -0.02 (p=0.540) | 0.05 | 3 |

### US sector rotation (published 2026-12-23) — `us-sectors`

2026-12-24 to 2026-12-31 (5 sessions) · fee 0.05% per side · XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY

*Fewer than 20 sessions: ranked by return; annualised, regression and inferential statistics are not shown yet.*

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Breadth Budget](../submissions/breadth-budget/) | other | – | -0.8% | – | -1.5% | – | – | – | – | – | 1 |
| 2 | **1/N buy and hold** ◆ | benchmark | – | -1.2% | – | -1.7% | – | – | – | – | – | – |

## Ledger track: decisions committed before each open

Each decision is committed to the repository by a scheduled workflow before the session it trades opens; entries whose workflow run cannot be verified, and sessions without an entry, count as holds.

### AAPL (TradingAgents paper window) (decisions from 2026-10-23) — `us-aapl`

2026-10-26 to 2026-12-31 (47 sessions) · fee 0.05% per side · AAPL

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | -0.32 | -1.9% | -9.7% | -8.9% | – | – | – | – | – | – |
| 1 | [Ledger canary (1/N)](../submissions/ledger-canary/) | baseline | -0.32 | -1.9% | -9.7% | -8.9% | 5.4× | 1.00 | 0.0% | +0.00 (p=1.000) | 0.45 | 1 |

### AAPL (TradingAgents paper window) (decisions from 2026-10-28) — `us-aapl`

2026-10-29 to 2026-12-31 (44 sessions) · fee 0.05% per side · AAPL

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | -0.63 | -3.0% | -16.2% | -8.9% | – | – | – | – | – | – |
| 1 | [TradingAgents](../submissions/tradingagents/) | llm | -0.63 | -3.0% | -16.2% | -8.9% | 5.7× | 1.00 | 0.0% | +0.00 (p=1.000) | 0.40 | 1 |

### AMZN (TradingAgents paper window) (decisions from 2026-10-28) — `us-amzn`

2026-10-29 to 2026-12-31 (44 sessions) · fee 0.05% per side · AMZN

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | 1.62 | 9.3% | 66.3% | -9.8% | – | – | – | – | – | – |
| 2 | [TradingAgents](../submissions/tradingagents/) | llm | -0.89 | -5.9% | -29.5% | -14.8% | 40.1× | 0.82 | -76.0% (t=-1.6) | -2.50 (p=0.950) | 0.36 | 1 |

### GOOGL (TradingAgents paper window) (decisions from 2026-10-28) — `us-googl`

2026-10-29 to 2026-12-31 (44 sessions) · fee 0.05% per side · GOOGL

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | -0.11 | -1.9% | -10.6% | -12.4% | – | – | – | – | – | – |
| 2 | [TradingAgents](../submissions/tradingagents/) | llm | -0.74 | -1.5% | -8.5% | -3.1% | 22.9× | 0.08 | -8.0% (t=-0.4) | -0.63 (p=0.575) | 0.38 | 1 |

◆ marks the 1/N buy-and-hold benchmark (equal weights at the start of the period, never rebalanced); every ΔSharpe is measured against it over the same sessions.

**Metrics.** Computed from daily simple returns with a zero risk-free rate. *Sharpe*: mean/std × √(periods per year); with several seeds, mean ± standard deviation of per-seed Sharpe ratios. *Return* (total over the window, net of fees), *CAGR*, *Max DD* (peak-to-trough, including the starting value) and *Beta*/*Alpha* (OLS of daily returns on the benchmark's; alpha annualised, *t* is Newey-West) are means across seeds. *Turnover/yr*: annualised traded notional (buys plus sells) over pre-trade equity. *ΔSharpe*: annualised Sharpe of the seed-averaged returns minus the benchmark's, with a one-sided paired stationary-bootstrap p-value (H1: better than 1/N). *DSR*: deflated Sharpe ratio of the seed-averaged returns, i.e. the probability the true Sharpe is positive after accounting for the submission's `trials` and for the dispersion of Sharpe ratios across this table (Bailey & López de Prado, 2014).
