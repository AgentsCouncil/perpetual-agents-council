# Bibliography and sources

Two kinds of sources feed this project, and they are treated differently:

- **Method** (how to measure and decide): papers and books. They shape the code and the tests.
- **Market voices** (analysts, essays, shows): their opinions are not trusted. Each dated call is
  extracted, entered at publish time, resolved forward against the real price, and scored against an
  analyst who always says LONG at the same horizon. A voice earns influence only through that record.

Every source has a status: **in use**, **measured** (being scored, no influence yet), **planned**, or
**noise** (excluded, with the reason).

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
| Karpathy, `llm-council` (GitHub) | models rank each other's answers blind before a Manager agent synthesizes | proposed |
| Karpathy, `autoresearch` (GitHub) | an unattended loop edits code against a fixed evaluation it cannot touch | in use |
| Karpathy, *Neural Networks: Zero to Hero* (lectures) | train/dev/test discipline; start from the simplest baseline | proposed |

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

## Market voices

| voice | why | status |
|---|---|---|
| Benjamin Cowen (Into The Cryptoverse) | cycle and log-regression analysis with dated views | measured |
| Rekt Capital | weekly levels, halving windows | measured |
| Forward Guidance (show) | macro guests; each call credited to the guest who made it | measured |
| Jordi Visser | AI / Nasdaq → crypto | measured |
| Arthur Hayes (essays) | liquidity → crypto, explicit calls; known to talk his book | measured |
| Michael Howell (Capital Wars) | global liquidity cycle | planned as a data method (most posts are paywalled: no calls extracted) |
| Lyn Alden | global liquidity | planned as a data method (no full text in the public feed) |
| Peter Schiff | anti-bitcoin rhetoric frequency, as a sentiment thermometer only | planned |
| Hype channels (permanent bulls) | — | noise: no falsifiable calls; usable only as a contrarian thermometer |
| Channels whose audience did not match the claimed owner | — | noise: possible impersonation, excluded |

## What we treat as noise

- Opinions without a date, a side and a horizon: nothing to score.
- Win-rate claims without a baseline: a permanent bull wins in a rising market.
- Backtests: every result here is forward-only.
- "Whales bought" without price structure: tracked by the grounding report, not acted on alone.
