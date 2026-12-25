# Week 4 Verdict: Buy and Hold vs Momentum — Draft

> **Draft written with Claude**, using the real results of `py backtest.py` and `py backtest.py BHP`.
> Copy what you agree with into `week4_verdict.md`, in your own words.

## The scores (31 March 2015 – 30 December 2025)

| Stock | Agent | Final value | Total return % | Worst drawdown % | Trades |
|---|---|---|---|---|---|
| VALE | Buy and Hold | 495,474 | 395.5 | −75.1 | 1 |
| VALE | **Momentum** | **522,125** | **422.1** | **−53.9** | 55 |
| BHP | **Buy and Hold** | **288,029** | **188.0** | −59.5 | 1 |
| BHP | Momentum | 89,731 | −10.3 | **−56.9** | 69 |

Charts: `charts/race_VALE.png`, `charts/race_BHP.png`

## Three Momentum trades on VALE, checked against the price chart

1. **Trade 5 — BUY on 1 March 2016 at $1.53.** VALE's lowest point was $1.03 on 25 January 2016,
   so Momentum bought about five weeks after the bottom, once the 20-day average had climbed above
   the 50-day. It was late, but it caught the start of the big 2016 recovery.
2. **Trades 21–22 — BUY on 23 January 2019 at $7.72, SELL on 7 February 2019 at $5.85.** Two days
   after buying, the Brumadinho dam collapsed. The moving averages are slow, so the agent only sold
   two weeks later, at the lowest price of that whole period, a loss of about 24%. Trend signals
   cannot react to a sudden shock.
3. **Trade 28 — SELL on 10 February 2020 at $6.23, then trade 29 — BUY on 18 May 2020 at $4.84.**
   The agent was already out before the COVID crash (VALE bottomed at $3.54 on 23 March 2020) and
   bought back about 22% cheaper than it sold. This is trend-following working as intended.

## Verdict (five sentences)

1. On VALE, Momentum won: it turned 100,000 into 522,125 (+422.1%), ahead of Buy and Hold's 495,474
   (+395.5%).
2. On BHP the result flipped completely: Buy and Hold almost tripled the money (+188.0%) while
   Momentum ended with a small loss (−10.3%), so the winner depends on the stock.
3. Buy and Hold had the scarier worst drawdown on both stocks (−75.1% on VALE and −59.5% on BHP,
   against −53.9% and −56.9%), because Momentum sat in cash during the 2015–16 crash.
4. The trades show why: Momentum buys late and sells late, which works in long crashes like 2015–16
   and COVID, but loses in sudden shocks like Brumadinho and in sideways years like 2022–2025 on BHP,
   where every false crossing cost money and a fee.
5. What surprised me most is that the "smart" robot needed 55–69 trades to do about as well as, or
   much worse than, a robot that traded once.

## What Mom said

*Ask her: "Do real traders use trend-following like this? When does it fail?" Write her answer here.*
