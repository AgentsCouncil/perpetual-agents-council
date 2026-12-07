# Exit replay

The same real board entries, replayed on 5-minute candles under each pre-listed exit policy (see `council/replay.py`). R = result / risk at the initial stop, net of fees, without funding. Each policy counts as a trial for multiple-testing discounts.

| policy | trades | expectancy (R) | win rate | total R | best trade (R) | still open |
|---|---|---|---|---|---|---|
| as_traded | 1094 | -0.026 | 45% | -28.27 | +8.13 | 0 |
| engine_only | 1094 | +0.000 | 50% | +0.51 | +4.59 | 10 |
| fixed_2r | 1094 | +0.013 | 43% | +14.51 | +1.99 | 11 |
| trail_no_clock | 1094 | +0.277 | 44% | +302.81 | +17.71 | 30 |
| trail_1r | 1094 | +0.199 | 51% | +217.31 | +18.21 | 21 |
| trail_2r | 1094 | +0.357 | 39% | +390.89 | +17.21 | 60 |
| half_then_trail | 1094 | +0.181 | 45% | +198.50 | +9.29 | 30 |
| half_if_weak | 413 | +0.638 | 49% | +263.59 | +17.21 | 18 |

The learning arm alone:

| policy | trades | expectancy (R) | win rate | total R | best trade (R) | still open |
|---|---|---|---|---|---|---|
| as_traded | 115 | +0.070 | 47% | +8.09 | +5.22 | 0 |
| engine_only | 115 | +0.074 | 51% | +8.50 | +4.59 | 0 |
| fixed_2r | 115 | +0.104 | 48% | +11.91 | +1.98 | 0 |
| trail_no_clock | 115 | +0.656 | 57% | +75.41 | +6.75 | 2 |
| trail_1r | 115 | +0.385 | 61% | +44.26 | +6.49 | 1 |
| trail_2r | 115 | +0.895 | 57% | +102.92 | +7.16 | 4 |
| half_then_trail | 115 | +0.545 | 59% | +62.67 | +4.07 | 2 |
| half_if_weak | 115 | +0.782 | 57% | +89.93 | +7.16 | 4 |

By the entry's vote strength (weak below 0.25): does a weak thesis do better taking half at its target?

| thesis | trades | as traded | trail 2R behind | half at 1.5R, then trail | weak takes half, strong trails |
|---|---|---|---|---|---|
| weak | 139 | -0.130 | +0.426 | +0.216 | +0.216 |
| strong | 274 | +0.038 | +0.852 | +0.517 | +0.852 |

Sample: 1094 trades. Below about 150 trades no policy difference is evidence; this table shows direction, not proof.
