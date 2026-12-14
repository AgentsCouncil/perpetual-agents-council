# Exit replay

The same real board entries, replayed on 5-minute candles under each pre-listed exit policy (see `council/replay.py`). R = result / risk at the initial stop, net of fees, without funding. Each policy counts as a trial for multiple-testing discounts.

| policy | trades | expectancy (R) | win rate | total R | best trade (R) | still open |
|---|---|---|---|---|---|---|
| as_traded | 1285 | -0.032 | 44% | -41.55 | +8.13 | 0 |
| engine_only | 1285 | -0.006 | 50% | -7.66 | +4.59 | 34 |
| fixed_2r | 1285 | +0.002 | 43% | +2.83 | +1.99 | 35 |
| trail_no_clock | 1285 | +0.203 | 44% | +261.09 | +17.71 | 116 |
| trail_1r | 1285 | +0.145 | 51% | +186.81 | +18.21 | 83 |
| trail_2r | 1285 | +0.264 | 40% | +339.31 | +17.21 | 146 |
| half_then_trail | 1285 | +0.126 | 45% | +162.49 | +9.29 | 116 |
| half_if_weak | 478 | +0.522 | 48% | +249.29 | +17.21 | 42 |

The learning arm alone:

| policy | trades | expectancy (R) | win rate | total R | best trade (R) | still open |
|---|---|---|---|---|---|---|
| as_traded | 121 | +0.066 | 46% | +7.94 | +5.22 | 0 |
| engine_only | 121 | +0.069 | 51% | +8.30 | +4.59 | 2 |
| fixed_2r | 121 | +0.108 | 48% | +13.12 | +1.99 | 0 |
| trail_no_clock | 121 | +0.622 | 56% | +75.26 | +6.75 | 3 |
| trail_1r | 121 | +0.373 | 60% | +45.11 | +6.49 | 2 |
| trail_2r | 121 | +0.841 | 55% | +101.76 | +7.16 | 5 |
| half_then_trail | 121 | +0.517 | 58% | +62.51 | +4.07 | 3 |
| half_if_weak | 121 | +0.742 | 55% | +89.78 | +7.16 | 5 |

By the entry's vote strength (weak below 0.25): does a weak thesis do better taking half at its target?

| thesis | trades | as traded | trail 2R behind | half at 1.5R, then trail | weak takes half, strong trails |
|---|---|---|---|---|---|
| weak | 160 | -0.119 | +0.326 | +0.151 | +0.151 |
| strong | 318 | +0.015 | +0.708 | +0.432 | +0.708 |

By the vote's last reading while open (weak below 0.25): does a weak thesis do better taking half at its target?

| thesis | trades | as traded | trail 2R behind | half at 1.5R, then trail | weak takes half, strong trails |
|---|---|---|---|---|---|
| weak | 34 | -0.064 | -0.126 | -0.009 | - |
| strong | 27 | +0.011 | -0.195 | -0.173 | - |

Sample: 1285 trades. Below about 150 trades no policy difference is evidence; this table shows direction, not proof.
