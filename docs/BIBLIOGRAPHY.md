# Bibliography and sources

Where the method comes from. As the project evolves, every idea we take from someone else's work is
listed here, with its status: **in use**, **planned**, or **studied** (read and compared, nothing taken yet).

Opinions from market analysts and news are never a source of method. They are treated as data: each dated
call is entered when published, resolved against the real price later, and scored. A voice earns
influence only through that record.

## Open-source projects

These repositories shaped how we build, and we are grateful to their authors. We read them for ideas; none
of their code runs in this project.

| repository | what we learned | status |
|---|---|---|
| [karpathy/autoresearch](https://github.com/karpathy/autoresearch) | an unattended loop edits code against a fixed evaluation it cannot touch: the base of our improvement loops | in use |
| [karpathy/llm-council](https://github.com/karpathy/llm-council) | models rank each other's answers blind before a final synthesis | in use (shadow test) |
| [karpathy/nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero) | train, dev and test discipline; start from the simplest baseline | in use |
| [virattt/ai-hedge-fund](https://github.com/virattt/ai-hedge-fund) | agents with distinct roles and a tamper-evident decision record, close to our own design | studied |
| [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | bull and bear debate between agents; a reminder that a model already knows the future of past dates, so its decisions cannot be backtested honestly | studied |
| [qrak/LLM_trader](https://github.com/qrak/LLM_trader) | the closest project to ours: code checks a model's claims against the numbers, and rejected signals are stored too | studied (storing rejected signals is planned) |
| [freqtrade/freqtrade](https://github.com/freqtrade/freqtrade) | tests that catch indicators peeking at future data | planned |
| [jesse-ai/jesse](https://github.com/jesse-ai/jesse) | shuffling trades to ask whether a result could be luck | planned |
| [TA-Lib/ta-lib-python](https://github.com/TA-Lib/ta-lib-python), [bukosabino/ta](https://github.com/bukosabino/ta) | reference implementations to cross-check our indicators | planned |
| [nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader) | execution design, for the real capital phase | studied |

## Measurement and statistics

| source | what we use | status |
|---|---|---|
| Murphy (1973), "A New Vector Partition of the Probability Score", *J. Applied Meteorology* | Brier = reliability − resolution + uncertainty | in use |
| Gneiting & Raftery (2007), "Strictly Proper Scoring Rules", *JASA* | why the Brier score rewards honest probabilities | in use |
| Benjamini & Hochberg (1995), *JRSS B* | false discovery control across many indicator tests | in use |
| Grinold & Kahn, *Active Portfolio Management* | information coefficient; many weak independent signals beat one strong one | in use |
| Harvey, Liu & Zhu (2016), "…and the Cross-Section of Expected Returns", *RFS* | with many tests, t > 3, not 2 | in use (promotion bar) |
| Bailey & López de Prado (2014), "The Deflated Sharpe Ratio", *J. Portfolio Management* | discount results by the number of variants tried | planned (results page) |
| Bailey, Borwein, López de Prado & Zhu (2014), "Pseudo-Mathematics and Financial Charlatanism", *Notices of the AMS* | backtest overfitting; why the record is forward-only | in use |
| López de Prado (2018), *Advances in Financial Machine Learning* | triple-barrier labels, meta-labeling (a model decides size and "whether", not the side) | planned |
| Tetlock & Gardner (2015), *Superforecasting* | base rate first, then evidence; calibration | in use (thesis prompt) |
| Kahneman, Sibony & Sunstein (2021), *Noise* | independent judgments before discussion | in use (theses before the vote) |
| Lo (2004), "The Adaptive Markets Hypothesis", *J. Portfolio Management* | edges change with the regime | in use (E4 regime weights) |

## Trading method and risk

| source | what we use | status |
|---|---|---|
| Carver, *Systematic Trading* (2015), *Advanced Futures Trading Strategies* (2023) | scaled forecasts, forecast combination, diversification multiplier, volatility targeting | planned (vote and sizing) |
| Moskowitz, Ooi & Pedersen (2012), "Time Series Momentum", *JFE*; Hurst, Ooi & Pedersen (2017) | trend across horizons, volatility-scaled | in use (price structure readers) |
| Thorp, "The Kelly Criterion in Blackjack, Sports Betting and the Stock Market" (2006) | sizing from measured edge; fractional Kelly | planned (only after expectancy is measured) |
| Van Tharp, *Trade Your Way to Financial Freedom* | results in R multiples; expectancy | in use (results page) |

## Crypto market evidence

| source | finding | status |
|---|---|---|
| Liu & Tsyvinski (2021), "Risks and Returns of Cryptocurrency", *RFS* | time-series momentum and attention predict returns; classic macro factors do not | in use |
| Liu, Tsyvinski & Wu (2022), "Common Risk Factors in Cryptocurrency", *J. Finance* | market, size and momentum factors | in use |
| Makarov & Schoar (2020), "Trading and Arbitrage in Cryptocurrency Markets", *JFE* | cross-exchange premiums carry flow information | measured (Coinbase premium observer) |
| Griffin & Shams (2020), "Is Bitcoin Really Untethered?", *J. Finance* | stablecoin issuance after drops | measured (stablecoin observer) |
| Schmeling, Schrimpf & Todorov (2023), "Crypto Carry", BIS working paper | high funding and basis precede crashes | in use (derivatives, squeeze) |
| Brunnermeier, Nagel & Pedersen (2008), "Carry Trades and Currency Crashes" | crowded carry crashes asymmetrically | in use (squeeze) |
| Iyer (2022), "Cryptic Connections", IMF | crypto–equity correlation rose after 2020 | in use (tech equities reader) |
| Cong, Li, Tang & Yang (2023), "Crypto Wash Trading", *Management Science* | small-venue volume is inflated | in use (large venues only) |

## What we treat as noise

- Opinions without a date, a side and a horizon: nothing to score.
- Win-rate claims without a baseline: a permanent bull wins in a rising market.
- Backtests: every result here is forward-only.
- "Whales bought" without price structure: tracked by the grounding report, not acted on alone.
