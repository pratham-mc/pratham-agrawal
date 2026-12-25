# AI Trading Agents — Iron Ore Market Simulator

This project replays about ten years of real stock market history, one day at a time, and lets three
"robot traders" (agents) decide when to buy and sell with fake money. The stocks are big mining
companies (Vale, BHP, Rio Tinto, Fortescue) whose prices move with iron ore — the commodity my mother
trades professionally. The goal is to find out, honestly, which simple strategy works best in a crash,
a boom and a slump, and to explain why.

> No real money is ever used. Everything is a simulation on past data.

**The three agents**
1. **Buy and Hold** — buys on day one and never sells. The baseline everyone must beat.
2. **Momentum** — buys when the 20-day average is above the 50-day average (trend up), sells when below.
3. **Hybrid** — follows the trend too, but also checks the news mood, and holds when the two disagree.

---

## Where things are

```
ai-trading-agents/
├── README.md              ← this page
├── requirements.txt       ← the Python libraries the project needs
├── LEARNING_LOG.md        ← date, what broke, how I fixed it
│
├── week1_practice.py      ← Week 1: first script, draws a chart from sample.csv
├── sample.csv             ← a tiny made-up price table, only for Week 1 practice
│
├── download_data.py       ← Week 2: downloads real prices into data/
├── indicators.py          ← Week 2: adds the 20-day and 50-day moving averages
├── charts.py              ← Week 2: draws price + moving average charts into charts/
│
├── agents.py              ← the trading robots: Buy and Hold, Momentum, Hybrid
├── backtest.py            ← the backtester, the scoring, and the tournament between the agents
│
├── events.csv             ← Week 5: 36 real market-moving iron ore headlines, 2015–2025
├── sentiment.py           ← Weeks 5–6: scores the headlines; builds the daily news mood
│
├── data/                  ← real price CSVs (filled when you run download_data.py)
├── charts/                ← saved chart images
├── results/               ← saved result tables (scores, trades, scored headlines)
└── notes/                 ← written work, one file per week
```

## How to run it (on your own computer)

1. Open the **`ai-trading-agents`** folder in VS Code (File → Open Folder). The scripts look for
   `data/`, `charts/` and `results/` next to them, so open this folder itself, not the folder above it.
2. Open the terminal in VS Code (Terminal → New Terminal) and install the libraries once:
   ```bash
   py -m pip install -r requirements.txt
   ```
3. Run the scripts in this order:
   ```bash
   py download_data.py
   ```
   ```bash
   py charts.py
   ```
   ```bash
   py sentiment.py
   ```
   ```bash
   py backtest.py
   ```
   ```bash
   py backtest.py BHP
   ```

`py` is Windows' shortcut to the normal Python. (On this laptop, `python` points to a different
Python that belongs to another program, so use `py`.)

`download_data.py` needs the internet. It only has to run once; after that the prices are saved in `data/`.

**What each run makes**

| Command | Prints | Saves |
|---|---|---|
| `py charts.py` | — | `charts/VALE_sma.png` … (price + moving averages) |
| `py sentiment.py` | every headline with both scores, the disagreements, who called VALE's next move better | `results/events_scored.csv`, `results/disagreements.csv`, `charts/news_events_VALE.png` |
| `py backtest.py` | the results table, how often the news mattered, the Momentum trades | `results/results_VALE.csv`, `results/trades_VALE.csv`, `charts/race_VALE.png`, `charts/tournament_VALE.png` |

---

## Checklist

**Week 1 — Understand the market, set up tools**
- [x] Interview Mom (about 90 min, record with permission)
- [ ] Write it up → `notes/week1_domain_brief.md`
- [x] Install Python, VS Code (+ Python extension)
- [x] Project README (this page)
- [x] `week1_practice.py` — run it and see a chart appear

**Week 2 — Real data and signal charts**
- [x] `download_data.py`, `indicators.py`, `charts.py`
- [x] Run `download_data.py` → 4 CSVs appear in `data/`
- [x] Run `charts.py` → 4 charts appear in `charts/`
- [ ] Show the charts to Mom → write `notes/week2_mom_chart_notes.md`

**Week 3 — The backtester**
- [x] `backtest.py` with the backtester and the scoring code; the Buy and Hold agent in `agents.py`
- [x] Run it → Buy and Hold chart and the printed statistics
- [ ] Write the "no peeking" rule in your own words → `notes/week3_no_peeking_rule.md`

**Week 4 — The Momentum agent**
- [x] `agents.py` with the Momentum agent
- [x] Run `py backtest.py` and `py backtest.py BHP` → `charts/race_VALE.png`, `charts/race_BHP.png` and the scores
- [x] Draft verdict with 3 real trades → `notes/week4_verdict_draft.md`
- [ ] Rewrite it in your own words → `notes/week4_verdict.md`
- [ ] Ask Mom about trend-following → add her answer to `notes/week4_verdict.md`

**Week 5 — Reading the news**
- [x] `events.csv` — 36 real market-moving headlines, including every event the plan asks for
- [x] `sentiment.py` — VADER scores and LLM views, saved to `results/events_scored.csv`
- [x] The disagreement table, real results and the draft finding → `notes/week5_sentiment_finding.md`
- [ ] Rewrite the finding in your own words
- [ ] Check the headlines with Mom (questions at the end of the Week 5 notes)

**Week 6 — The Hybrid agent**
- [x] `build_news_signal` in `sentiment.py` and `hybrid_agent` in `agents.py`
- [x] Three-way tournament in `backtest.py` → `charts/tournament_VALE.png`, `results/results_VALE.csv`
- [x] Real results table and draft eight-sentence analysis → `notes/week6_tournament.md`
- [ ] Rewrite the analysis in your own words; ask Mom what she does when chart and news disagree

The project rule: AI tools can help write code, but I must be able to explain every line I keep.
