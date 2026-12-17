# Exit replay

The same real board entries, replayed on 5-minute candles under each pre-listed exit policy (see `council/replay.py`). R = result / risk at the initial stop, net of fees, without funding. Each policy counts as a trial for multiple-testing discounts.

| policy | trades | expectancy (R) | win rate | total R | best trade (R) | still open |
|---|---|---|---|---|---|---|
| as_traded | 1354 | -0.035 | 44% | -47.58 | +8.13 | 0 |
| engine_only | 1354 | -0.004 | 50% | -5.04 | +4.59 | 24 |
| fixed_2r | 1354 | +0.005 | 43% | +7.25 | +1.99 | 25 |
| trail_no_clock | 1354 | +0.228 | 44% | +308.41 | +17.71 | 95 |
| trail_1r | 1354 | +0.165 | 52% | +223.59 | +18.21 | 49 |
| trail_2r | 1354 | +0.289 | 40% | +391.95 | +17.21 | 137 |
| half_then_trail | 1354 | +0.148 | 45% | +199.83 | +9.29 | 95 |
| half_if_weak | 503 | +0.559 | 50% | +281.02 | +17.21 | 42 |

The learning arm alone:

| policy | trades | expectancy (R) | win rate | total R | best trade (R) | still open |
|---|---|---|---|---|---|---|
| as_traded | 121 | +0.066 | 46% | +7.94 | +5.22 | 0 |
| engine_only | 121 | +0.069 | 51% | +8.30 | +4.59 | 2 |
| fixed_2r | 121 | +0.108 | 48% | +13.12 | +1.99 | 0 |
| trail_no_clock | 121 | +0.630 | 57% | +76.19 | +6.75 | 3 |
| trail_1r | 121 | +0.381 | 60% | +46.04 | +6.49 | 2 |
| trail_2r | 121 | +0.849 | 56% | +102.70 | +7.16 | 5 |
| half_then_trail | 121 | +0.524 | 59% | +63.45 | +4.07 | 3 |
| half_if_weak | 121 | +0.750 | 56% | +90.71 | +7.16 | 5 |

By the entry's vote strength (weak below 0.25): does a weak thesis do better taking half at its target?

| thesis | trades | as traded | trail 2R behind | half at 1.5R, then trail | weak takes half, strong trails |
|---|---|---|---|---|---|
| weak | 171 | -0.097 | +0.346 | +0.180 | +0.180 |
| strong | 332 | +0.008 | +0.754 | +0.481 | +0.754 |

By the vote's last reading while open (weak below 0.25): does a weak thesis do better taking half at its target?

| thesis | trades | as traded | trail 2R behind | half at 1.5R, then trail | weak takes half, strong trails |
|---|---|---|---|---|---|
| weak | 44 | -0.034 | +0.306 | +0.396 | - |
| strong | 40 | +0.057 | +0.246 | +0.178 | - |

Sample: 1354 trades. Below about 150 trades no policy difference is evidence; this table shows direction, not proof.
