# Research code

The code behind [the studies](../docs/STUDIES.md): BTC's cycle, global liquidity, bottom signatures, the
phases of a bear market and sizing by phase. It uses free public data only and needs no account or key.

| file | what it does |
|---|---|
| `council/archive.py` | downloads the public series and stamps each value with the moment it became public; `Archive.asof(name, t)` returns only what anyone could read at time `t` |
| `council/cyclepanel.py` | the studies' code and the daily cycle panel built from it |
| `tools/study_cycle.py` | study 1: the anatomy of each cycle, and the S&P 500 by year of the US presidential term |
| `tools/study_liquidity.py` | study 2: does liquidity lead BTC, chosen on 2013-2019, judged on 2020-2026, against a placebo |
| `tools/study_bottoms.py` | studies 3 and 4: bottom signatures, and 28-day shorts by phase of the bear market |
| `tools/study_phase_sizing.py` | study 5: sizing by phase, walk-forward |

## Run it

```
pip install requests
cd research
python -c "from council import archive; print(archive.refresh())"    # downloads the series (a few minutes)
PYTHONPATH=. python tools/study_cycle.py
PYTHONPATH=. python tools/study_liquidity.py
PYTHONPATH=. python tools/study_bottoms.py
PYTHONPATH=. python tools/study_phase_sizing.py
```

The data is saved in `research/data/observatory/` and is not part of this repository. Sources: CoinMetrics
community data (price, realized value, exchange flows, hash rate), FRED (Federal Reserve balance sheet,
Treasury account, reverse repo, rates, credit, jobs, ECB and BoJ balance sheets, exchange rates), DefiLlama
(stablecoin supply), Binance (funding, hourly candles), Bitstamp (hourly candles before 2017), Yahoo
Finance (index closes), alternative.me (fear and greed). Each is read as numbers only.

Results will move a little from day to day as new data arrives and as sources revise their history.
