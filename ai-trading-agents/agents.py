"""
The trading robots ("agents").

An agent is just a function. It looks at the price history up to today
and answers with one word: "buy", "sell" or "hold".
All agents live in this one file: Buy and Hold (Week 3), Momentum (Week 4), Hybrid (Week 6).
"""
import pandas as pd


def buy_and_hold(history):
    # Says "buy" every day. On day one it spends all the cash, so after that
    # there is no money left to buy with, and it simply holds forever.
    # This is the lazy baseline every smarter agent has to beat.
    return "buy"


def momentum_agent(history):
    # Week 4. Philosophy: "the trend is your friend".
    # Prices that started rising often keep rising for a while.
    today = history.iloc[-1]     # the most recent day the agent can see
    fast = today["SMA_20"]       # 20-day average: reacts quickly
    slow = today["SMA_50"]       # 50-day average: reacts slowly

    if pd.isna(fast) or pd.isna(slow):
        return "hold"            # not enough days yet to work out the averages

    if fast > slow:
        return "buy"             # uptrend: be in the market
    else:
        return "sell"            # downtrend: get out and wait in cash


def hybrid_agent(history):
    # Week 6. Philosophy: "two signals must roughly agree".
    # Like a real trader, it checks the chart AND the news before acting.
    #   - trend UP   and news not bearish  -> buy
    #   - trend DOWN and news not bullish  -> sell
    #   - the two disagree                 -> hold and stay careful
    today = history.iloc[-1]     # the most recent day the agent can see
    fast, slow, news = today["SMA_20"], today["SMA_50"], today["news"]
    # news: +1 bullish, -1 bearish, 0 no news (see build_news_signal in sentiment.py)

    if pd.isna(fast) or pd.isna(slow):
        return "hold"            # not enough days yet to work out the averages

    trend_up = fast > slow

    if trend_up and news >= 0:
        return "buy"             # trend up, news not bearish
    if (not trend_up) and news <= 0:
        return "sell"            # trend down, news not bullish
    return "hold"                # signals disagree: stay put
