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

2026-10-15 to 2026-12-02 (49 sessions) · fee 0.1% per side · BTCUSDT, ETHUSDT, BNBUSDT, EOSUSDT, BCCUSDT, NEOUSDT, ADAUSDT, LTCUSDT, XRPUSDT, ONTUSDT

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [LSTM forecast](../submissions/lstm-forecast/) | forecast | -3.74 ± 0.39 | -19.0% | -78.8% | -24.5% | 311.6× | 0.56 | 4.6% (t=0.1) | +1.73 (p=0.132) | 0.04 | 3 |
| 2 | [Minimum variance](../submissions/minimum-variance/) | baseline | -5.15 | -26.2% | -89.6% | -29.1% | 10.6× | 0.82 | 5.4% (t=0.1) | +0.45 (p=0.350) | 0.01 | 1 |
| 3 | [Trend following (200d SMA)](../submissions/trend-following/) | baseline | -5.17 | -16.4% | -73.7% | -18.7% | 10.6× | 0.49 | 3.9% (t=0.3) | +0.43 (p=0.266) | 0.01 | 1 |
| 4 | [SAC](../submissions/sac/) | rl | -5.31 ± 0.80 | -26.0% | -89.2% | -27.1% | 179.7× | 0.77 | -6.0% (t=-0.2) | +0.02 (p=0.449) | 0.01 | 3 |
| 5 | [Momentum (top 3)](../submissions/momentum/) | baseline | -5.43 | -29.6% | -92.7% | -31.8% | 20.0× | 0.92 | 0.2% (t=0.0) | +0.16 (p=0.432) | 0.01 | 1 |
| 6 | [Inverse volatility](../submissions/inverse-volatility/) | baseline | -5.55 | -30.8% | -93.6% | -32.6% | 9.4× | 0.97 | 1.9% (t=0.2) | +0.05 (p=0.420) | 0.01 | 1 |
| 7 | [A2C](../submissions/a2c/) | rl | -5.56 ± 0.10 | -28.0% | -91.3% | -29.4% | 23.1× | 0.87 | 1.2% (t=0.0) | +0.03 (p=0.340) | 0.01 | 3 |
| 8 | [1/N monthly rebalance](../submissions/equal-weight-monthly/) | baseline | -5.57 | -31.8% | -94.2% | -33.3% | 8.0× | 1.00 | 1.2% (t=0.9) | +0.02 (p=0.194) | 0.01 | 1 |
| 9 | **1/N buy and hold** ◆ | baseline | -5.60 | -31.8% | -94.2% | -33.3% | 7.4× | 1.00 | 0.0% | – | 0.01 | – |
| 10 | [PPO](../submissions/ppo/) | rl | -5.62 ± 0.10 | -28.7% | -91.9% | -29.6% | 60.7× | 0.88 | -1.6% (t=-0.4) | -0.03 (p=0.574) | 0.01 | 3 |
| 11 | [TD3](../submissions/td3/) | rl | -5.98 ± 0.44 | -29.4% | -92.3% | -30.5% | 157.4× | 0.84 | -20.5% (t=-1.0) | -0.46 (p=0.930) | 0.00 | 3 |
| 12 | [DDPG](../submissions/ddpg/) | rl | -6.54 ± 0.93 | -31.5% | -93.9% | -32.0% | 185.7× | 0.83 | -46.5% (t=-1.7) | -1.02 (p=0.967) | 0.00 | 3 |
| 13 | [Cash](../submissions/cash/) | baseline | – | 0.0% | 0.0% | 0.0% | 0.0× | 0.00 | 0.0% | – | – | 1 |

### Crypto majors (published 2026-10-16) — `crypto-majors`

2026-10-17 to 2026-12-02 (47 sessions) · fee 0.1% per side · BTCUSDT, ETHUSDT, BNBUSDT, EOSUSDT, BCCUSDT, NEOUSDT, ADAUSDT, LTCUSDT, XRPUSDT, ONTUSDT

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [PPO (tuned)](../submissions/ppo-tuned/) | rl | -5.36 ± 0.35 | -27.3% | -91.5% | -28.7% | 74.8× | 0.88 | 5.4% (t=0.3) | +0.16 (p=0.241) | 0.00 | 3 |
| 2 | [SAC (tuned)](../submissions/sac-tuned/) | rl | -5.37 ± 0.33 | -29.2% | -93.1% | -31.6% | 245.2× | 0.92 | -0.3% (t=-0.1) | +0.09 (p=0.393) | 0.00 | 3 |
| 3 | **1/N buy and hold** ◆ | benchmark | -5.60 | -31.3% | -94.6% | -33.4% | – | – | – | – | – | – |

### Crypto majors (published 2026-11-02) — `crypto-majors`

2026-11-03 to 2026-12-02 (30 sessions) · fee 0.1% per side · BTCUSDT, ETHUSDT, BNBUSDT, EOSUSDT, BCCUSDT, NEOUSDT, ADAUSDT, LTCUSDT, XRPUSDT, ONTUSDT

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Decision Transformer](../submissions/decision-transformer/) | rl | -5.36 ± 0.45 | -10.3% | -62.9% | -12.3% | 16.6× | 0.41 | -4.2% (t=-0.2) | -0.16 (p=0.738) | 0.00 | 3 |
| 2 | **1/N buy and hold** ◆ | benchmark | -5.69 | -23.6% | -96.2% | -27.6% | – | – | – | – | – | – |
| 3 | [IQL](../submissions/iql/) | rl | -5.79 ± 0.11 | -22.8% | -95.7% | -26.4% | 28.5× | 0.94 | -5.9% (t=-0.6) | -0.11 (p=0.907) | 0.00 | 3 |
| 4 | [CVaR-PPO](../submissions/cvar-ppo/) | rl | -5.79 ± 0.15 | -21.6% | -94.8% | -25.2% | 63.4× | 0.89 | -5.7% (t=-0.5) | -0.11 (p=0.896) | 0.00 | 3 |
| 5 | [Behaviour cloning](../submissions/bc/) | rl | -6.05 ± 0.23 | -19.9% | -93.1% | -22.5% | 31.6× | 0.76 | -24.7% (t=-1.2) | -0.54 (p=0.934) | 0.00 | 3 |
| 6 | [CQL](../submissions/cql/) | rl | -6.95 ± 0.02 | -23.1% | -95.9% | -26.6% | 14.9× | 0.74 | -78.1% (t=-1.3) | -1.27 (p=0.802) | 0.00 | 3 |

### US multi-asset allocation (published 2026-10-14) — `us-multi-asset`

2026-10-15 to 2026-12-02 (34 sessions) · fee 0.05% per side · SPY, QQQ, IWM, EFA, EEM, TLT, IEF, LQD, GLD, VNQ

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Minimum variance](../submissions/minimum-variance/) | baseline | -0.02 | -0.1% | -0.4% | -1.9% | 8.5× | -0.00 | -0.2% (t=-0.0) | +0.97 (p=0.400) | 0.50 | 1 |
| 2 | [Momentum (top 3)](../submissions/momentum/) | baseline | -0.60 | -3.4% | -22.7% | -13.4% | 12.6× | 1.94 | 11.5% (t=0.4) | +0.40 (p=0.343) | 0.41 | 1 |
| 3 | [TD3](../submissions/td3/) | rl | -0.60 ± 1.19 | -1.0% | -6.5% | -6.7% | 149.1× | 0.85 | 7.9% (t=0.5) | +0.58 (p=0.216) | 0.44 | 3 |
| 4 | [DDPG](../submissions/ddpg/) | rl | -0.63 ± 0.24 | -2.2% | -14.8% | -9.2% | 153.9× | 1.19 | 5.6% (t=0.3) | +0.30 (p=0.284) | 0.40 | 3 |
| 5 | [Inverse volatility](../submissions/inverse-volatility/) | baseline | -0.73 | -1.3% | -9.2% | -5.5% | 9.5× | 0.73 | 3.1% (t=0.5) | +0.27 (p=0.285) | 0.40 | 1 |
| 6 | [SAC](../submissions/sac/) | rl | -0.96 ± 0.15 | -2.4% | -16.3% | -7.1% | 62.4× | 1.03 | 0.4% (t=0.2) | +0.03 (p=0.463) | 0.36 | 3 |
| 7 | **1/N buy and hold** ◆ | baseline | -1.00 | -2.4% | -16.2% | -7.3% | 7.4× | 1.00 | 0.0% | – | 0.36 | – |
| 8 | [1/N monthly rebalance](../submissions/equal-weight-monthly/) | baseline | -1.01 | -2.4% | -16.5% | -7.4% | 7.7× | 1.01 | -0.1% (t=-0.4) | -0.01 (p=0.637) | 0.36 | 1 |
| 9 | [Trend following (200d SMA)](../submissions/trend-following/) | baseline | -1.02 | -1.7% | -11.8% | -5.0% | 7.4× | 0.69 | -0.7% (t=-0.1) | -0.02 (p=0.520) | 0.36 | 1 |
| 10 | [A2C](../submissions/a2c/) | rl | -1.05 ± 0.10 | -2.3% | -16.0% | -6.7% | 20.9× | 0.94 | -0.9% (t=-0.3) | -0.06 (p=0.682) | 0.35 | 3 |
| 11 | [PPO](../submissions/ppo/) | rl | -1.11 ± 0.18 | -2.4% | -16.2% | -6.8% | 31.5× | 0.91 | -1.7% (t=-0.9) | -0.11 (p=0.879) | 0.35 | 3 |
| 12 | [LSTM forecast](../submissions/lstm-forecast/) | forecast | -1.63 ± 0.97 | -4.7% | -28.9% | -9.2% | 59.7× | 1.20 | -13.8% (t=-0.7) | -0.67 (p=0.898) | 0.28 | 3 |
| 13 | [Cash](../submissions/cash/) | baseline | – | 0.0% | 0.0% | 0.0% | 0.0× | 0.00 | 0.0% | – | – | 1 |

### US multi-asset allocation (published 2026-10-16) — `us-multi-asset`

2026-10-19 to 2026-12-02 (32 sessions) · fee 0.05% per side · SPY, QQQ, IWM, EFA, EEM, TLT, IEF, LQD, GLD, VNQ

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | -1.08 | -2.4% | -17.7% | -7.3% | – | – | – | – | – | – |
| 2 | [PPO (tuned)](../submissions/ppo-tuned/) | rl | -1.12 ± 0.11 | -2.3% | -17.0% | -6.8% | 33.4× | 0.93 | -0.6% (t=-0.3) | -0.04 (p=0.617) | 0.04 | 3 |
| 3 | [SAC (tuned)](../submissions/sac-tuned/) | rl | -1.22 ± 0.10 | -2.5% | -18.0% | -6.7% | 30.6× | 0.91 | -2.0% (t=-1.1) | -0.13 (p=0.921) | 0.03 | 3 |

### US multi-asset allocation (published 2026-11-02) — `us-multi-asset`

2026-11-03 to 2026-12-02 (21 sessions) · fee 0.05% per side · SPY, QQQ, IWM, EFA, EEM, TLT, IEF, LQD, GLD, VNQ

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Decision Transformer](../submissions/decision-transformer/) | rl | -0.96 ± 0.24 | -1.4% | -15.4% | -5.5% | 20.2× | 0.77 | 1.6% (t=0.1) | +0.11 (p=0.376) | 0.08 | 3 |
| 2 | [IQL](../submissions/iql/) | rl | -1.05 ± 0.05 | -1.8% | -19.8% | -6.9% | 23.2× | 0.95 | 1.2% (t=0.3) | +0.07 (p=0.425) | 0.07 | 3 |
| 3 | [Behaviour cloning](../submissions/bc/) | rl | -1.09 ± 0.20 | -1.6% | -17.8% | -5.9% | 29.5× | 0.83 | 0.4% (t=0.5) | +0.03 (p=0.470) | 0.07 | 3 |
| 4 | **1/N buy and hold** ◆ | benchmark | -1.11 | -2.0% | -21.8% | -7.4% | – | – | – | – | – | – |
| 5 | [CVaR-PPO](../submissions/cvar-ppo/) | rl | -1.20 ± 0.05 | -1.9% | -20.8% | -6.7% | 37.6× | 0.89 | -1.6% (t=-0.8) | -0.09 (p=0.841) | 0.07 | 3 |
| 6 | [CQL](../submissions/cql/) | rl | -1.22 ± 0.19 | -2.5% | -26.0% | -8.0% | 22.3× | 1.12 | -2.3% (t=-0.3) | -0.10 (p=0.601) | 0.07 | 3 |

### US sector rotation (published 2026-10-14) — `us-sectors`

2026-10-15 to 2026-12-02 (34 sessions) · fee 0.05% per side · XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Inverse volatility](../submissions/inverse-volatility/) | baseline | 1.04 | 2.3% | 18.0% | -7.0% | 9.2× | 1.00 | 5.6% (t=1.4) | +0.32 (p=0.084) | 0.65 | 1 |
| 2 | [DDPG](../submissions/ddpg/) | rl | 0.86 ± 0.61 | 2.2% | 18.3% | -8.6% | 165.4× | 1.02 | 5.6% (t=0.2) | +0.23 (p=0.367) | 0.64 | 3 |
| 3 | **1/N buy and hold** ◆ | baseline | 0.72 | 1.5% | 11.6% | -7.1% | 7.4× | 1.00 | 0.0% | – | 0.60 | – |
| 4 | [1/N monthly rebalance](../submissions/equal-weight-monthly/) | baseline | 0.69 | 1.4% | 10.9% | -7.2% | 7.8× | 1.01 | -0.7% (t=-1.1) | -0.04 (p=0.856) | 0.60 | 1 |
| 5 | [PPO](../submissions/ppo/) | rl | 0.65 ± 0.25 | 1.2% | 9.2% | -6.4% | 30.5× | 0.89 | -1.1% (t=-0.2) | -0.08 (p=0.661) | 0.59 | 3 |
| 6 | [A2C](../submissions/a2c/) | rl | 0.63 ± 0.14 | 1.2% | 9.1% | -6.5% | 15.7× | 0.91 | -1.4% (t=-0.4) | -0.09 (p=0.766) | 0.59 | 3 |
| 7 | [SAC](../submissions/sac/) | rl | 0.56 ± 1.14 | 1.4% | 12.4% | -6.3% | 109.0× | 0.90 | 0.4% (t=-0.3) | +0.01 (p=0.508) | 0.60 | 3 |
| 8 | [Minimum variance](../submissions/minimum-variance/) | baseline | 0.10 | 0.1% | 0.4% | -6.2% | 8.8× | 0.86 | -9.1% (t=-0.9) | -0.62 (p=0.821) | 0.51 | 1 |
| 9 | [TD3](../submissions/td3/) | rl | -0.08 ± 0.14 | -0.4% | -2.8% | -7.2% | 109.1× | 0.89 | -12.4% (t=-0.7) | -0.81 (p=0.804) | 0.49 | 3 |
| 10 | [LSTM forecast](../submissions/lstm-forecast/) | forecast | -0.29 ± 0.93 | -1.2% | -7.6% | -8.6% | 77.3× | 1.05 | -20.2% (t=-0.8) | -1.10 (p=0.879) | 0.45 | 3 |
| 11 | [Trend following (200d SMA)](../submissions/trend-following/) | baseline | -0.39 | -0.8% | -6.0% | -6.1% | 6.8× | 0.78 | -15.0% (t=-2.8) | -1.11 (p=0.942) | 0.44 | 1 |
| 12 | [Momentum (top 3)](../submissions/momentum/) | baseline | -1.75 | -5.4% | -33.8% | -12.3% | 12.8× | 1.06 | -52.1% (t=-1.7) | -2.48 (p=0.940) | 0.25 | 1 |
| 13 | [Cash](../submissions/cash/) | baseline | – | 0.0% | 0.0% | 0.0% | 0.0× | 0.00 | 0.0% | – | – | 1 |

### US sector rotation (published 2026-10-16) — `us-sectors`

2026-10-19 to 2026-12-02 (32 sessions) · fee 0.05% per side · XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | 0.58 | 1.1% | 9.2% | -7.1% | – | – | – | – | – | – |
| 2 | [SAC (tuned)](../submissions/sac-tuned/) | rl | 0.57 ± 0.17 | 1.0% | 8.1% | -6.5% | 25.1× | 0.91 | -0.3% (t=-0.1) | -0.02 (p=0.581) | 0.11 | 3 |
| 3 | [PPO (tuned)](../submissions/ppo-tuned/) | rl | 0.45 ± 0.05 | 0.8% | 6.1% | -6.5% | 34.6× | 0.91 | -2.1% (t=-0.8) | -0.13 (p=0.841) | 0.10 | 3 |

### US sector rotation (published 2026-11-02) — `us-sectors`

2026-11-03 to 2026-12-02 (21 sessions) · fee 0.05% per side · XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [IQL](../submissions/iql/) | rl | -0.15 ± 0.49 | -0.4% | -4.5% | -5.9% | 31.9× | 0.83 | 4.0% (t=0.3) | +0.23 (p=0.263) | 0.11 | 3 |
| 2 | [CVaR-PPO](../submissions/cvar-ppo/) | rl | -0.28 ± 0.10 | -0.6% | -6.7% | -6.4% | 36.1× | 0.89 | 2.6% (t=0.7) | +0.14 (p=0.194) | 0.11 | 3 |
| 3 | [CQL](../submissions/cql/) | rl | -0.37 ± 0.80 | -0.8% | -8.7% | -5.0% | 26.7× | 0.77 | -1.4% (t=-0.0) | -0.05 (p=0.543) | 0.10 | 3 |
| 4 | [Behaviour cloning](../submissions/bc/) | rl | -0.39 ± 0.19 | -0.8% | -8.7% | -6.3% | 32.6× | 0.86 | 0.1% (t=0.1) | +0.01 (p=0.491) | 0.10 | 3 |
| 5 | **1/N buy and hold** ◆ | benchmark | -0.41 | -0.9% | -10.4% | -7.2% | – | – | – | – | – | – |
| 6 | [Decision Transformer](../submissions/decision-transformer/) | rl | -1.07 ± 1.29 | -0.3% | -3.0% | -2.4% | 11.8× | 0.33 | 0.2% (t=-0.3) | +0.02 (p=0.480) | 0.10 | 3 |

## Ledger track: decisions committed before each open

Each decision is committed to the repository by a scheduled workflow before the session it trades opens; entries whose workflow run cannot be verified, and sessions without an entry, count as holds.

### AAPL (TradingAgents paper window) (decisions from 2026-10-23) — `us-aapl`

2026-10-26 to 2026-12-02 (27 sessions) · fee 0.05% per side · AAPL

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | 0.87 | 2.1% | 21.1% | -4.9% | – | – | – | – | – | – |
| 1 | [Ledger canary (1/N)](../submissions/ledger-canary/) | baseline | 0.87 | 2.1% | 21.1% | -4.9% | 9.3× | 1.00 | 0.0% | +0.00 (p=1.000) | 0.61 | 1 |

### AAPL (TradingAgents paper window) (decisions from 2026-10-28) — `us-aapl`

2026-10-29 to 2026-12-02 (24 sessions) · fee 0.05% per side · AAPL

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | 0.47 | 0.9% | 9.6% | -4.9% | – | – | – | – | – | – |
| 1 | [TradingAgents](../submissions/tradingagents/) | llm | 0.47 | 0.9% | 9.6% | -4.9% | 10.5× | 1.00 | 0.0% | +0.00 (p=1.000) | 0.56 | 1 |

### AMZN (TradingAgents paper window) (decisions from 2026-10-28) — `us-amzn`

2026-10-29 to 2026-12-02 (24 sessions) · fee 0.05% per side · AMZN

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | 1.68 | 6.2% | 88.7% | -9.8% | – | – | – | – | – | – |
| 2 | [TradingAgents](../submissions/tradingagents/) | llm | -2.16 | -8.6% | -60.9% | -14.8% | 73.5× | 0.78 | -142.3% (t=-1.8) | -3.84 (p=0.953) | 0.25 | 1 |

### GOOGL (TradingAgents paper window) (decisions from 2026-10-28) — `us-googl`

2026-10-29 to 2026-12-02 (24 sessions) · fee 0.05% per side · GOOGL

| # | Strategy | Kind | Sharpe | Return | CAGR | Max DD | Turnover/yr | Beta | Alpha (t) | ΔSharpe vs 1/N | DSR | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **1/N buy and hold** ◆ | benchmark | 0.59 | 1.6% | 18.2% | -11.2% | – | – | – | – | – | – |
| 2 | [TradingAgents](../submissions/tradingagents/) | llm | -0.99 | -1.5% | -15.1% | -3.1% | 42.0× | 0.11 | -18.1% (t=-0.5) | -1.57 (p=0.674) | 0.39 | 1 |

◆ marks the 1/N buy-and-hold benchmark (equal weights at the start of the period, never rebalanced); every ΔSharpe is measured against it over the same sessions.

**Metrics.** Computed from daily simple returns with a zero risk-free rate. *Sharpe*: mean/std × √(periods per year); with several seeds, mean ± standard deviation of per-seed Sharpe ratios. *Return* (total over the window, net of fees), *CAGR*, *Max DD* (peak-to-trough, including the starting value) and *Beta*/*Alpha* (OLS of daily returns on the benchmark's; alpha annualised, *t* is Newey-West) are means across seeds. *Turnover/yr*: annualised traded notional (buys plus sells) over pre-trade equity. *ΔSharpe*: annualised Sharpe of the seed-averaged returns minus the benchmark's, with a one-sided paired stationary-bootstrap p-value (H1: better than 1/N). *DSR*: deflated Sharpe ratio of the seed-averaged returns, i.e. the probability the true Sharpe is positive after accounting for the submission's `trials` and for the dispersion of Sharpe ratios across this table (Bailey & López de Prado, 2014).
