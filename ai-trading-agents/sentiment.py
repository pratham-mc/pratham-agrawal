"""
Weeks 5 and 6: reading the news.

Week 5: score every headline in events.csv in two ways, and compare both with
what VALE's share price really did next.
  - VADER: a general-purpose mood scorer. It reads a sentence and gives a number
    from -1 (very negative) to +1 (very positive). It knows nothing about markets.
  - LLM view: the answer of an AI (Claude) to the plan's question:
    "Is this headline BULLISH (price up), BEARISH (price down) or NEUTRAL
     for iron ore prices?" The answers are typed into events.csv.

Week 6: build_news_signal() turns the events into a daily "news mood"
that the Hybrid agent can look up, one number per trading day.

Run:      py sentiment.py
Creates:  results/events_scored.csv   every headline with both scores
          results/disagreements.csv   only the rows where VADER and the LLM disagree
          charts/news_events_VALE.png VALE's price with every news event marked on it
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
from indicators import load_prices

EVENTS_FILE = "events.csv"
DAYS_AHEAD = 5   # "what happened next" = VALE's move over the next 5 trading days
MOODS = {"BULLISH": 1, "BEARISH": -1, "NEUTRAL": 0}   # LLM view -> number


def same_time_zone(day, index):
    """Some price files store dates with a time zone. If they do, give the event
    date the same time zone, so Python can compare the two."""
    if index.tz is not None:
        return day.tz_localize(index.tz)
    return day


# ---------- Week 5 ----------

def vader_to_view(score):
    # VADER's own rule of thumb: +0.05 or more is positive, -0.05 or less is negative.
    # To compare it with the LLM, we treat positive as BULLISH and negative as BEARISH.
    if score >= 0.05:
        return "BULLISH"
    if score <= -0.05:
        return "BEARISH"
    return "NEUTRAL"


def add_vader_scores(events):
    # Imported here, not at the top, so backtest.py can use build_news_signal
    # even on a computer where vaderSentiment is not installed yet.
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

    analyzer = SentimentIntensityAnalyzer()
    events["vader_score"] = events["headline"].apply(
        lambda h: analyzer.polarity_scores(h)["compound"]  # -1 (very negative) to +1
    )
    events["vader_view"] = events["vader_score"].apply(vader_to_view)
    return events


def describe_move(change):
    if pd.isna(change):
        return "no price data"
    if change > 0:
        return f"VALE rose {change}%"
    if change < 0:
        return f"VALE fell {-change}%"
    return "VALE was flat"


def add_what_happened_next(events, prices):
    """VALE's % change from the close BEFORE the news to the close
    DAYS_AHEAD trading days later (the news day itself counts as day 1).
    Measured from the real prices, so nobody has to remember it."""
    changes = []
    for day in events["date"]:
        day = same_time_zone(day, prices.index)
        before = prices.index[prices.index < day]    # trading days before the news
        after = prices.index[prices.index >= day]    # the news day and the days after
        if len(before) == 0 or len(after) < DAYS_AHEAD:
            changes.append(float("nan"))  # the news is outside the downloaded prices
            continue
        start = prices["Close"].loc[before[-1]]
        end = prices["Close"].loc[after[DAYS_AHEAD - 1]]
        changes.append(round((end / start - 1) * 100, 1))
    events["vale_next_5d_pct"] = changes
    events["what_happened_next"] = events["vale_next_5d_pct"].apply(describe_move)
    return events


def hit_rate(events, view_column):
    """Out of the BULLISH/BEARISH calls, how many matched VALE's real direction?"""
    calls = events[(events[view_column] != "NEUTRAL") & events["vale_next_5d_pct"].notna()]
    went_up = calls["vale_next_5d_pct"] > 0
    right = ((calls[view_column] == "BULLISH") & went_up) | (
        (calls[view_column] == "BEARISH") & ~went_up
    )
    return int(right.sum()), len(calls)


def short(text, length=58):
    return text if len(text) <= length else text[: length - 3] + "..."


def draw_news_chart(events, prices):
    """VALE's price with a marker on every news day, coloured by the LLM view."""
    plt.figure(figsize=(13, 6))
    plt.plot(prices.index, prices["Close"], color="grey", linewidth=1, label="VALE price")

    styles = {"BULLISH": ("green", "^"), "BEARISH": ("red", "v"), "NEUTRAL": ("blue", "o")}
    for view, (colour, marker) in styles.items():
        rows = events[events["llm_view"] == view]
        dates, closes = [], []
        for day in rows["date"]:
            after = prices.index[prices.index >= same_time_zone(day, prices.index)]
            if len(after) > 0:
                dates.append(after[0])                         # first trading day of the news
                closes.append(prices["Close"].loc[after[0]])
        plt.scatter(dates, closes, color=colour, marker=marker, s=70, zorder=3,
                    label=f"{view.capitalize()} news ({len(dates)})")

    plt.title("VALE price and the news events (colour = the LLM's view for iron ore)")
    plt.ylabel("Price (US$)")
    plt.grid(alpha=0.3)
    plt.legend()
    plt.savefig("charts/news_events_VALE.png", dpi=120, bbox_inches="tight")
    print("Saved charts/news_events_VALE.png")
    plt.show()


# ---------- Week 6 ----------

def build_news_signal(events_file, data_index):
    """Returns a pandas Series: for each trading day, the news mood.
    Days with no news get 0 (neutral). An event's mood lasts 5 trading days.
    If two events overlap, the later one wins (events.csv is in date order)."""
    events = pd.read_csv(events_file, parse_dates=["date"])
    signal = pd.Series(0.0, index=data_index)

    for _, row in events.iterrows():
        # use the LLM view: bullish = +1, bearish = -1, neutral = 0
        label = str(row["llm_view"]).strip().upper()
        if label not in MOODS:
            raise ValueError(f"llm_view on {row['date'].date()} must be BULLISH, BEARISH "
                             f"or NEUTRAL, not {row['llm_view']!r} - check events.csv")
        mood = MOODS[label]

        # find trading days on/after the event date and mark the next 5
        day = same_time_zone(row["date"], signal.index)
        after = signal.index[signal.index >= day][:5]
        signal.loc[after] = mood

    return signal


if __name__ == "__main__":
    os.makedirs("results", exist_ok=True)
    os.makedirs("charts", exist_ok=True)

    events = pd.read_csv(EVENTS_FILE, parse_dates=["date"])
    events = add_vader_scores(events)

    has_prices = os.path.exists("data/VALE.csv")
    if has_prices:
        prices = load_prices("data/VALE.csv")
        events = add_what_happened_next(events, prices)
    else:
        print("No data/VALE.csv - run py download_data.py first to also see what happened next.\n")

    # 1) Every headline with both scores
    table = events.copy()
    table["date"] = table["date"].dt.date
    table["headline"] = table["headline"].apply(short)
    columns = ["date", "headline", "vader_score", "vader_view", "llm_view"]
    if has_prices:
        columns.append("what_happened_next")
    print(f"All {len(events)} headlines\n")
    print(table[columns].to_string(index=False))

    saved = events.copy()
    saved["date"] = saved["date"].dt.date   # save dates as 2019-01-25, without a time
    saved.to_csv("results/events_scored.csv", index=False)
    print("\nSaved results/events_scored.csv")

    # 2) Where the general mood scorer and the market-minded LLM disagree
    disagree = events["vader_view"] != events["llm_view"]
    print(f"\nVADER and the LLM disagree on {disagree.sum()} of {len(events)} headlines\n")
    print(table.loc[disagree, columns].to_string(index=False))
    saved[disagree].to_csv("results/disagreements.csv", index=False)
    print("\nSaved results/disagreements.csv")

    # 3) Who called VALE's next move better? And the chart
    if has_prices:
        print(f"\nDid the call match VALE's move over the next {DAYS_AHEAD} trading days?")
        for name, column in [("VADER", "vader_view"), ("LLM", "llm_view")]:
            right, total = hit_rate(events, column)
            print(f"  {name}: right on {right} of {total} bullish/bearish calls")
        draw_news_chart(events, prices)
