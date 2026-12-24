# results/

Saved result tables go here. They are made by the scripts, so you never edit them by hand.

| File | Made by | What is in it |
|---|---|---|
| `events_scored.csv` | `py sentiment.py` | every headline with its VADER score, LLM view and what VALE did next |
| `disagreements.csv` | `py sentiment.py` | only the headlines where VADER and the LLM disagree |
| `results_VALE.csv` | `py backtest.py` | the tournament results table (one row per agent) |
| `trades_VALE.csv` | `py backtest.py` | every trade every agent made |
