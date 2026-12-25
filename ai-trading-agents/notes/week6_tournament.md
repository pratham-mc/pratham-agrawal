# Week 6: The Hybrid Agent — Trend Plus News

> **Draft written with Claude.** The numbers are real outputs of `backtest.py`, run on the real
> 2015–2025 prices (your own run of `py backtest.py` gives the same table). Rewrite the sentences in
> your own words before they go into the report, and make sure you can explain every one.

## 1. How the Hybrid agent thinks (the design, in plain English)

The Momentum agent only looks at the price lines. The Hybrid agent asks a second question:
**"What is the news mood right now?"**

| Trend (20-day vs 50-day average) | News mood | Hybrid does |
|---|---|---|
| UP | not bearish (bullish or no news) | **BUY** |
| DOWN | not bullish (bearish or no news) | **SELL** |
| UP | bearish | **HOLD** — signals disagree, stay careful |
| DOWN | bullish | **HOLD** — signals disagree, stay careful |

This "two signals must roughly agree" idea is like a real trader who checks both the chart and the
news before acting. When there is no news, the Hybrid agent behaves exactly like Momentum.

## 2. How the news becomes a daily number

`build_news_signal()` in `sentiment.py` turns `events.csv` into one number per trading day:

- **+1** on the day of a BULLISH headline and the next 4 trading days
- **−1** for a BEARISH headline, the same way
- **0** on every other day (no news, or a NEUTRAL headline)

It uses the LLM view, not VADER, because Week 5 showed VADER does not read market news well.
The news mood only starts on the day of the event — never before it — so the Hybrid agent cannot
peek at news from the future.

## 3. The tournament results (VALE, 31 March 2015 – 30 December 2025, 2,705 trading days)

From `results/results_VALE.csv`:

| Agent | Final value | Total return % | Worst drawdown % | Number of trades |
|---|---|---|---|---|
| Buy and Hold | 495,474 | 395.5 | −75.1 | 1 |
| Momentum | 522,125 | 422.1 | −53.9 | 55 |
| **Hybrid** | **524,463** | **424.5** | **−53.7** | 55 |

```
News was active on 171 of 2705 trading days.
On 48 of those days the Hybrid agent answered differently from Momentum.
```

Chart: `charts/tournament_VALE.png`

**The same tournament on the other three stocks** (`py backtest.py BHP`, `RIO`, `FMG_AX`):

| Stock | Buy and Hold | Momentum | Hybrid | Winner |
|---|---|---|---|---|
| VALE | +395.5% | +422.1% | **+424.5%** | Hybrid, by a hair |
| BHP | **+188.0%** | −10.3% | −13.8% | Buy and Hold |
| RIO | **+326.9%** | +157.3% | +157.3% | Buy and Hold |
| FMG_AX | **+2,953.9%** | +810.6% | +810.6% | Buy and Hold |

## 4. My analysis (eight sentences)

*Draft:*

1. On VALE, the Hybrid agent finished with the most money: 524,463 from the starting 100,000, a
   return of 424.5%, just ahead of Momentum (522,125) and Buy and Hold (495,474).
2. The two trend-following agents were also far less scary to hold: their worst drawdown was about
   −54%, against −75.1% for Buy and Hold, mainly because they sat in cash during the 2015–16 crash
   while Buy and Hold fell to about 40,000.
3. But the Hybrid agent beat Momentum by only 2,338, less than half a percent, with exactly the
   same 55 trades, so on VALE the news barely changed anything.
4. The reason is that the news was active on only 171 of 2,705 trading days (about 6%), and on all
   the other days the Hybrid agent simply copied Momentum.
5. Even on the 48 days when the news changed its answer, only 2 of them changed what it actually
   did: on the rest it said "hold" instead of "buy" while it already owned the shares (or "hold"
   instead of "sell" while already in cash), which does nothing — that is also why on RIO and
   Fortescue the Hybrid and Momentum agents finished exactly level.
6. Across all four stocks, adding news helped a little on VALE, hurt a little on BHP (−13.8%
   against −10.3%) and made no difference on RIO and Fortescue, so my honest conclusion is that 36
   events are far too few to matter over ten years.
7. Week 5 also showed a deeper problem: the news labels describe the iron ore price, not VALE
   shares, and after the three disasters at Vale's own mines the LLM said "bullish" while VALE fell
   9–16% the following week.
8. The biggest finding is not about news at all: trend-following beat the lazy Buy and Hold only on
   VALE, where avoiding the 2015–16 crash mattered most, while on BHP, RIO and Fortescue simply
   buying and holding won by a lot.

## 5. Honest limitations

- Only 36 news events in ten years, so the news signal is switched off on most days.
- Each event's mood lasts exactly 5 trading days — a simple rule, not a measured one.
- The news is counted on the day it happened. Some news came out after the market closed, so in
  real life a trader could only act on it the next day.
- The LLM labelled the headlines with hindsight (see the Week 5 notes).

## 6. What to ask Mom

*"When the chart says one thing and the news says another, what do you do?"* Write her answer here.
