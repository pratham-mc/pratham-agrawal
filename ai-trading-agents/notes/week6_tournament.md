# Week 6: The Hybrid Agent — Trend Plus News

> **Draft written with Claude.** The rules and explanations are ready. The numbers come from your
> own run of `py backtest.py`; fill in the blanks (`__`), then rewrite the sentences in your own
> words before they go into the report.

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

## 3. The tournament results (VALE, full period)

*Paste the table `py backtest.py` prints (also saved as `results/results_VALE.csv`):*

| Agent | Final value | Total return % | Worst drawdown % | Number of trades |
|---|---|---|---|---|
| Buy and Hold | | | | |
| Momentum | | | | |
| Hybrid | | | | |

*And the two lines it prints under the table:*

```
News was active on __ of __ trading days.
On __ of those days the Hybrid agent answered differently from Momentum.
```

Chart: `charts/tournament_VALE.png`

## 4. My analysis (eight sentences)

*Draft — fill in the blanks from your table:*

1. Over the full period on VALE, **__________** finished with the most money: __________ from the
   starting 100,000, a total return of __%.
2. The least scary agent to hold was **__________**, whose worst drawdown was __%, compared with
   __% for Buy and Hold.
3. The Hybrid agent finished with __________, which is (more / less / almost the same) than the
   Momentum agent's __________.
4. The main reason the two are so close is that the news was only active on __ of about __ trading
   days, so on almost every other day the Hybrid agent simply copied Momentum.
5. On the __ days when the news did change its answer, it made the agent wait instead of trading,
   which (helped / hurt) because __________.
6. Adding news therefore (helped / hurt / barely mattered), and my honest guess is that 36 events
   are far too few to move the result much over ten years.
7. There is also a deeper problem from Week 5: the news labels describe the iron ore price, but the
   agent trades VALE shares, and at Brumadinho those two went in opposite directions.
8. If the Hybrid agent does not win, that is still a useful result: a sensible idea can fail for
   clear reasons, and the next step would be more news, labelled on the day it happened, and labels
   about the company as well as the commodity.

## 5. Honest limitations

- Only 36 news events in ten years, so the news signal is switched off on most days.
- Each event's mood lasts exactly 5 trading days — a simple rule, not a measured one.
- The news is counted on the day it happened. Some news came out after the market closed, so in
  real life a trader could only act on it the next day.
- The LLM labelled the headlines with hindsight (see the Week 5 notes).

## 6. What to ask Mom

*"When the chart says one thing and the news says another, what do you do?"* Write her answer here.
