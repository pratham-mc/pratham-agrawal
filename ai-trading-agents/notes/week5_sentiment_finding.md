# Week 5: Reading the News — "General Sentiment Is Not Market Sentiment"

> **Draft written with Claude.** The tables and numbers are real outputs of `sentiment.py`, run on the real 2015–2025 prices. The sentences are a
> starting point: rewrite them in your own words before they go into the report, and make sure you
> can explain every one.

## 1. What I built

**The headline dataset (`events.csv`).** Free news services do not give ten years of old headlines,
so the project uses a small, hand-picked dataset instead: **36 real market-moving events from
2015 to 2025**, one row each. The headlines are short, headline-style summaries of what happened
on that day, written for this project rather than copied from one newspaper. They cover every
event the plan asks for:

| Required by the plan | Rows in `events.csv` |
|---|---|
| The 2015–16 iron ore crash (below $40) | 2015-07-08, 2015-12-08, then the 2016-03-07 rebound |
| January 2019: the Brumadinho dam disaster | 2019-01-25, plus the follow-ups on 2019-01-29 and 2019-02-04 |
| 2020–21: China's stimulus super-rally (above $200) | 2020-05-22, 2020-12-21, 2021-05-12 (record above $230) |
| 2021–23: the Evergrande / China property crisis | 2021-09-20, 2021-12-09, 2022-07-14, 2023-08-08, 2023-08-17, 2024-01-29 |
| Australian cyclone / port shutdown stories | 2019-03-25 (Veronica), 2023-04-13 (Ilsa), 2025-02-13 (Zelia) |

**Two ways of scoring each headline.**
1. **VADER** (`vaderSentiment`) — a general-purpose mood scorer built for everyday text such as
   social media posts. It gives a number from −1 (very negative) to +1 (very positive). Using
   VADER's own rule of thumb, +0.05 or more counts as positive (read here as BULLISH), −0.05 or less
   as negative (BEARISH), and anything in between as NEUTRAL.
2. **An LLM (Claude)**, asked the exact question from the plan for every headline:
   *"You are an iron ore market analyst. Is this headline BULLISH (price up), BEARISH (price down),
   or NEUTRAL for iron ore prices? Answer in one word, then one sentence of reasoning."*
   The answers are in the `llm_view` and `llm_reason` columns of `events.csv`.

**What happened next.** Instead of typing it in by hand, `sentiment.py` measures it from the real
price data: VALE's % change from the close *before* the news to the close five trading days later.

## 2. The results

**VADER vs the LLM**

| | Count |
|---|---|
| Headlines | 36 |
| VADER and the LLM agree | **14** |
| VADER and the LLM disagree | **22** |
| Headlines VADER scored exactly 0.000 ("no emotion found") | **19** |
| LLM views | 17 bullish, 18 bearish, 1 neutral |

**The disagreement table** (from `results/disagreements.csv`)

| Date | Headline | VADER score | VADER | LLM |
|---|---|---|---|---|
| 2015-11-05 | Dam bursts at Samarco iron ore mine in Brazil, owned by Vale and BHP | +0.000 | NEUTRAL | BULLISH |
| 2015-12-08 | Iron ore trades below $40 a tonne as a global supply glut deepens | +0.000 | NEUTRAL | BEARISH |
| 2016-04-21 | Iron ore climbs to $70 as Chinese traders pile into steel futures | +0.000 | NEUTRAL | BULLISH |
| **2019-01-25** | **Vale dam collapses at Brumadinho in Brazil, killing workers and halting mine operations** | **−0.765** | **BEARISH** | **BULLISH** |
| **2019-01-29** | **Vale to shut its upstream dams, cutting about 40 million tonnes of iron ore output a year** | **−0.128** | **BEARISH** | **BULLISH** |
| 2019-02-04 | Brazilian court orders Vale to halt its giant Brucutu mine | +0.000 | NEUTRAL | BULLISH |
| 2019-03-25 | Cyclone Veronica forces closure of Port Hedland and Dampier iron ore ports in Australia | +0.000 | NEUTRAL | BULLISH |
| 2019-08-01 | US announces new tariffs on $300 billion of Chinese goods | +0.000 | NEUTRAL | BEARISH |
| 2020-01-23 | China locks down the city of Wuhan to contain a new coronavirus | +0.000 | NEUTRAL | BEARISH |
| 2020-03-11 | WHO declares COVID-19 a global pandemic | +0.000 | NEUTRAL | BEARISH |
| 2021-05-12 | Iron ore hits a record high above $230 a tonne | +0.000 | NEUTRAL | BULLISH |
| 2021-05-24 | China vows to crack down on commodity speculation and hoarding | +0.000 | NEUTRAL | BEARISH |
| 2021-12-09 | Evergrande is declared in default by Fitch Ratings | +0.000 | NEUTRAL | BEARISH |
| 2022-02-24 | Russia invades Ukraine, a major exporter of iron ore and steel | +0.000 | NEUTRAL | BULLISH |
| 2022-03-28 | Shanghai begins a citywide COVID lockdown | +0.000 | NEUTRAL | BEARISH |
| 2023-04-13 | Cyclone Ilsa forces Port Hedland to halt iron ore shipments | +0.000 | NEUTRAL | BULLISH |
| 2023-08-17 | Evergrande files for bankruptcy protection in New York | +0.000 | NEUTRAL | BEARISH |
| 2024-01-29 | Hong Kong court orders Evergrande to be liquidated | +0.000 | NEUTRAL | BEARISH |
| 2024-09-24 | China announces its biggest stimulus package since the pandemic | +0.000 | NEUTRAL | BULLISH |
| **2024-10-25** | **Vale and BHP sign a $32 billion settlement over the 2015 Samarco dam disaster** | **−0.625** | **BEARISH** | **NEUTRAL** |
| 2025-02-13 | Cyclone Zelia forces Port Hedland to close | +0.000 | NEUTRAL | BULLISH |
| 2025-04-02 | US announces sweeping new tariffs on imports from around the world | +0.000 | NEUTRAL | BEARISH |

**Who called VALE's next move better?** (real prices, from `py sentiment.py`)

```
VADER: right on 9 of 17 bullish/bearish calls   (53%)
LLM:   right on 20 of 35 bullish/bearish calls  (57%)
```

Neither is much better than tossing a coin over five days. The LLM's best calls were the big
"risk" events, all bearish and all right: the August 2019 tariffs (VALE fell 10.4%), the Wuhan
lockdown (fell 11.0%), the pandemic declaration (fell 13.1%) and the April 2025 tariffs (fell 18.2%).
Its worst calls were the disasters at Vale's own mines — see the twist below.

## 3. The finding: "General sentiment is not market sentiment"

*Draft paragraph:*

VADER and the LLM disagreed on 22 of the 36 headlines, and the reasons are revealing. Most of the
time (19 headlines) VADER found no emotional words at all and scored the headline exactly zero,
even for events that moved the market a lot, such as "Iron ore hits a record high above $230 a
tonne" or "China announces its biggest stimulus package since the pandemic". A general mood scorer
reads words like "kills", "disaster" or "fears", not supply and demand. The clearest example is the
Brumadinho dam disaster in January 2019: VADER scored "Vale dam collapses at Brumadinho in Brazil,
killing workers and halting mine operations" as strongly negative (−0.765), which is right — it was
a tragedy. But for the iron ore price, the LLM called it bullish, because one of the world's largest
producers suddenly had less ore to sell, and less supply usually means higher prices; iron ore
prices did rise in the weeks after. Bad news for the world can be good news for a commodity's
price. The same idea explains the Samarco settlement in 2024: VADER saw the word "disaster" and
scored it −0.625, while the LLM saw a legal payment that does not change how much ore is mined or
bought, and called it neutral. So, to read the news like a trader, you need to ask "what does this
do to supply and demand?", not "does this sound happy or sad?".

**One more twist worth writing about:** "bullish for iron ore" is not always "bullish for VALE
shares". At Brumadinho the iron ore price rose, but Vale's own shares fell 16.3% in the next
five trading days, because the disaster was Vale's own dam, with huge costs and lost output for Vale
itself. The same happened every time the bad news was about Vale's own mines:

| Date | Event | LLM view (iron ore) | VALE, next 5 trading days |
|---|---|---|---|
| 2015-11-05 | Samarco dam bursts | BULLISH | fell 11.4% |
| 2019-01-25 | Brumadinho dam collapses | BULLISH | fell 16.3% |
| 2019-02-04 | Court halts the Brucutu mine | BULLISH | fell 9.4% |

The LLM was asked about the *iron ore price*, while our agents trade *VALE shares* — so a news
signal can be right about the commodity and still be wrong for the company.

## 4. Honest limitations

- The dataset is small (36 rows) and hand-picked: these are events we *know* were important, so it
  is not a random sample of everyday news.
- The LLM labelled the headlines years later. It may "know" what happened next, which a trader on
  the day could not — a kind of hindsight. A real-time test would need an analyst's view written on
  the day.
- "What happened next" uses VALE's share price, not the iron ore price itself, because free iron
  ore futures data is not available.

## 5. Questions to check with Mom

1. Are these the events you remember as the biggest of the last ten years? Is anything important
   missing?
2. Do you agree with the LLM's bullish / bearish call on each one? Which would you change, and why?
3. After Brumadinho, what happened on your screen that day — to iron ore, and to Vale?
4. Do you look at news sentiment tools at work? Do they make the same mistake VADER makes?
