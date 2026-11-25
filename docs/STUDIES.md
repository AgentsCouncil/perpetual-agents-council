# Studies: BTC's cycle, liquidity and the phases of a bear market

Research done apart from the trading loop, on free public data. Every value is stamped with the moment
it became public (a monthly series published six weeks late is read six weeks late), so no study reads
the future. The code is in [research/](../research/README.md) and anyone can run it again.

> **A warning before any number.** BTC has had four or five cycles since there is data. Everything
> below describes a handful of events. It is evidence to weigh, not a law, and none of it is a forecast.

Numbers as of 2026-11-24, on daily closes (intraday lows at bottoms and highs at tops go further).

## 1. The anatomy of the cycle

Top = the highest daily close in the two years after a halving; bottom = the lowest close after it.

| top | days to bottom | fall | bottom over realized price | first close under realized price, before the bottom | retracement of the prior cycle |
|---|---|---|---|---|---|
| 2013-12 | 406 | -84% | 0.56x | 102 days | 0.85 |
| 2017-12 | 364 | -84% | 0.69x | 26 days | 0.85 |
| 2021-11 | 366 | -77% | 0.75x | 149 days | 0.81 |
| 2025-10 (open) | 414 so far | -52% so far | never under so far (1.13x now) | - | 0.60 so far |

- **Realized price** (the average price at which each coin last moved, from public on-chain data) was
  under the price at every completed bottom, each time by less than the one before.
- **Weekly RSIs** at the bottoms: the 200-week RSI was 50.5-53.3 and never went much below 50; the 50-week
  RSI was 45-47; the 20-week RSI 37-40. The 7-week RSI fell under 20 several times in each bear market
  and marks nothing on its own.
- **The 200-week average** is not a reliable floor: the 2022 bottom closed 34% under it.
- **US election cycle.** In the S&P 500 since 1954, the index was higher 6 and 12 months after every
  one of 18 midterm elections (on average +14.5% after 12 months). BTC's 2018 and 2022 bottoms came in
  midterm years, 1 to 71 days after the election, after a last fall of 15% to 51%.

## 2. Does liquidity lead BTC?

The 13-week change of each driver against BTC's next 13 weeks, weekly since 2013. The lag was chosen on
2013-2019 and judged only on 2020-2026. Each correlation was set against a placebo: the driver's own
series shifted in time by one to six years, 200 times, which keeps its rhythm and breaks any link.

| driver | 2013-2019 | 2020-2026 (out of sample) | held? |
|---|---|---|---|
| global liquidity (Fed balance sheet net of the Treasury account and reverse repo, plus the ECB's and the BoJ's, in USD) | +0.33 | +0.39 (placebo p = 0.04) | yes |
| the dollar index | -0.35 | -0.40 | yes |
| M2, stablecoin supply, real yield, credit spread, financial conditions, the S&P 500 | best lag looked good | did not hold | no |

Split into quarters, both held in order in both halves: in the weakest quarter of liquidity (or the
strongest of the dollar), BTC's next 13 weeks averaged about -3% and rose about 35% of the time. China's
central bank is missing (no free weekly source), and overlapping weekly windows make any correlation
look better than it is: the placebo is there for that.

## 3. Bottom signatures

Each day since 2013, each signal either holds or not. "Near a bottom" = within 90 days of the 2015, 2018
or 2022 low. "Further fall" = how much lower the price went in the next year.

| signal | days on | share near a bottom | bottoms caught | further fall, median / worst |
|---|---|---|---|---|
| price under realized price | 623 | 61% | 3 of 3 | -10% / -48% |
| 200-week RSI <= 52, 50-week RSI <= 46.5, 330+ days since the top | 162 | 94% | 2 of 3 | -4% / -26% |
| price under realized price, 330+ days since the top | 538 | 62% | 3 of 3 | -8% / -48% |
| miners' hash rate falling (30-day under 60-day) | 858 | 16% | 3 of 3 | -17% / -56% |
| extreme fear (index <= 15) | 253 | 9% | 1 of 3 | -26% / -64% |
| negative funding for a week | 262 | 9% | 1 of 3 | -22% / -64% |

The slow-RSI combination fired for the first time in this cycle on 2026-11-15. Before, it fired 6 days
before the 2018 bottom and 36 days before the 2022 bottom. Two events.

## 4. When does a short stop paying?

Every day of each bear market since 2013, a 28-day short held at the close: what it earned, and how often
the price first rose 20% against it (enough to take out a 5x short).

| phase | short won | average | 20% rise against it |
|---|---|---|---|
| 0-90 days after the top | 74% | +9.7% | 14% |
| 90-360 days | 59-64% | +3% to +5% | 8-19% |
| 360-450 days | 44% | -1.7% | 26% |
| 450+ days | 33% | -11.7% | 37% |
| price 1.5-2.0x realized price | 68% | +6.1% | 13% |
| price 1.0-1.2x realized price | 50% | -1.0% | 20% |
| price under 0.8x realized price | 5% | -11.4% | 39% |

The short's edge belongs to the first months of a bear market and to prices far above the realized
price. Late in a bear market it turns into a coin flip with a heavy tail against it.

## 5. Sizing by phase (prepared, not running)

A rule built only from earlier bear markets and applied to the next one: a side keeps its full size where
it earned more than +2% a trade in that phase, half within +-2%, a quarter below -2%.

| bear market tested | rule built from | shorts per unit of risk, flat / by phase | longs, flat / by phase |
|---|---|---|---|
| 2017-2019 | 2013 | -1.1% / +2.2% | +1.1% / +3.1% |
| 2021-2023 | 2013, 2017 | +2.6% / +4.4% | -2.6% / +0.1% |
| 2025-2026 | 2013, 2017, 2021 | +2.5% / +4.0% | -2.5% / -2.8% |

It improved the shorts in each of the three held-out bear markets and the longs in two. It is prepared as
an experiment for the learning account and starts only after the cycle panel below has run for a few days,
so the two effects can be told apart.

## How the council uses this

Once a day the studies' code computes a **cycle panel**: the price against its realized price, days and
depth since the top, the weekly RSIs, the prior cycle's levels, which bottom signals are on with their
history, what shorts did from places like this, and the liquidity and dollar readings. The learning
account's Manager agent reads it as data, behind an experiment that is judged like any other. It is never
an order, and no person's view of where the cycle goes is in it.
