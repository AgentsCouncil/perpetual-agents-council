# Lessons from the drop

From 21 September to 5 December 2026, BTC's daily close fell from 86,579 to 43,607 (-49.6%). This page puts down
what our paper accounts and our studies showed in that fall. All of it is paper trading, and most samples are small.
It shows directions, not proof.

R means result divided by the amount at risk at the initial stop. One R lost is one full stop.

## 1. In a one-way market, being short is not skill

The learning account's board trades, week by week (weeks start on Monday, UTC):

| week | trades | win rate | R per trade | longs (R) | shorts (R) | BTC that week |
|---|---|---|---|---|---|---|
| 2 Nov | 32 | 38% | -0.07 | 8 (-2.7) | 24 (+0.4) | -5% |
| 9 Nov | 37 | 46% | +0.05 | 5 (-1.2) | 32 (+2.9) | -13% |
| 16 Nov | 26 | 54% | +0.12 | 1 (-0.2) | 25 (+3.3) | -6% |
| 23 Nov | 11 | 36% | -0.17 | 2 (-0.8) | 9 (-1.1) | -2% |
| 30 Nov (partial) | 5 | 100% | +1.49 | 0 | 5 (+7.5) | -15% |

- The longs lost in every week: 16 longs, -4.9R in all. With every long turned into a short, the period gives
  +17.9R instead of the +8.1R it made.
- The side the board voted was never right more often than a plain "short" call, 24 hours later, in any full week.
  At best it tied.
- No agent with a large sample beat a plain "short" call made at the same moments. The daily-trend reader was right
  85% of the time when it spoke with conviction, and it said "short" 96% of the time.
- What did change: the share of longs fell from a quarter to almost none, and the number of trades fell from 37 a
  week to 5. The board became more selective and stopped buying into the fall. That is following the trend, not
  reading the market better.

**Lesson:** a fall flatters every short. The real test of the board is the first weeks of a rise or of a range, when a
plain "short" call starts to lose.

## 2. Exits mattered more than entries

The [exit replay](EXIT-REPLAY.md) takes the real board entries and replays them on 5-minute candles under fixed exit
policies, net of fees.

| board trades | as traded | trailing stop, no time limit | trailing 1R | trailing 2R |
|---|---|---|---|---|
| all accounts (1,050) | -0.03R per trade | +0.30R | +0.21R | +0.39R |
| learning account (115) | +0.07R | +0.66R | +0.39R | +0.90R |

A second test kept each trade's real closing time and changed only the stop (learning account, 104 trades of the
current test period, +9.1R as traded):

| stop policy | result | trades better | trades worse |
|---|---|---|---|
| from +1R, trail 1.5 x the 4-hour average range behind the best price | **+13.1R** | 9 | 1 |
| from +1R, trail 2 x the 4-hour average range | +11.2R | 4 | 3 |
| from +1.5R, trail 1.5R | +11.2R | 5 | 2 |
| from +1R, trail 1R | +8.6R | 8 | 4 |
| from +1R, trail 0.5R (tight) | +7.6R | 15 | 10 |

- A tight trailing stop is worse than none: local pullbacks shake the trade out. The stop must leave room for them.
- The stop alone is worth about +4R. Most of the difference is elsewhere: the time limit on each trade, and the
  Manager agent closing early. Of the trades it closed by hand, 29 lost and 13 won.
- Caveats: a steady fall favours holding shorts; replayed trades overlap in time; the learning account has fewer
  than 150 trades. A trailing exit is a candidate for the next test period, not yet adopted.

## 3. What each power of the Manager agent was worth

Each kind of ruling, against simply following the vote, measured on the price 24 hours later (signed basis points
of the voted side):

| ruling | cases | against the vote |
|---|---|---|
| approve the vote | 173 | +7 bps |
| approve with a smaller size | 357 | -97 bps |
| wait | 212 | +47 bps |
| no trade | 540 | +47 bps |
| reject the vote | 33 | -64 bps |
| close by hand | 43 | about zero |

**Lesson:** the Manager agent added by waiting and cost by shrinking. Its estimates were cautious: stated 55% on
average, right 67% of the time.

## 4. Two strategies in one account hide each other

The learning account runs more than one strategy. In this test period its board trades made +170.77 USDT (104
trades, 47% won, winners about twice the size of losers), while a second strategy in the same account, buying the
fall in tranches, lost 72.70 USDT (32 trades). The account's balance went down on days when every position shown
in the meeting minutes was in profit. The minutes now show the board's balance and the other strategies apart.

**Lesson:** one account can hold several strategies, but each needs its own line in every report.

## 5. Altcoins in the drop

From BTC's top to 5 December, 28 liquid altcoins on daily closes:

- **None rose.** The median fell 52.6%. Eleven fell less than BTC: TRX -23%, VVV -35%, NEAR -36%, HYPE -37%,
  BCH -38%. The worst: APT -62%, ENA -61%, UNI -60%, DOT -59%.
- On days when BTC fell more than 2%, most of them fell 1.0 to 1.6 times as much. On days when it rose more than 2%,
  most rose less.
- Shorting the whole basket earned what shorting BTC earned (+49.6% each): the coins that fell less cancelled the
  ones that fell more.

Over 2.7 years of daily data (38 altcoins, a sample every 7 days, the next 30 days):

| BTC over the 30 days | altcoin fell in dollars | median altcoin | median BTC |
|---|---|---|---|
| down more than 10% | 92% | -23.7% | -17.0% |
| down 0 to 10% | 80% | -12.9% | -3.8% |
| up 0 to 10% | 47% | +0.8% | +3.9% |
| up more than 10% | 18% | +13.7% | +14.3% |

- Any altcoin lost against BTC over 30 days 62% of the time, with a median of -4.2%. But 12% of the time it gained
  more than 20% against BTC: shorting altcoins brings many small gains and, now and then, a very large loss.
- An altcoin that had been losing to BTC for 90 days kept losing over the next 30 days 60% of the time: no more
  than any altcoin. A weak chart against BTC adds nothing to the general bleed by itself.
- Correlations: decentralized-finance coins (UNI, AAVE, LDO, ARB, OP) move with ETH about as closely as with BTC
  (correlation about 0.6 to 0.7), and fall about as much as ETH on its strong down days.

**Lesson:** in a fall, altcoins fall, almost always. An edge over shorting BTC alone has to come from choosing the
coins: the ones that amplify BTC, and never the ones with a story of their own (an abnormal move against BTC on their
own news), which are the ones that break out of the bleed.

Caveat: the list is today's large coins, so coins that faded away are missing, and shorting costs funding, which
these numbers leave out.
