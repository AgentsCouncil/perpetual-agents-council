# Exit replay

The same real board entries, replayed on 5-minute candles under each pre-listed exit policy (see `council/replay.py`). R = result / risk at the initial stop, net of fees, without funding. Each policy counts as a trial for multiple-testing discounts.

| policy | trades | expectancy (R) | win rate | total R | best trade (R) | still open |
|---|---|---|---|---|---|---|
| as_traded | 1150 | -0.027 | 45% | -30.74 | +8.13 | 0 |
| engine_only | 1150 | -0.000 | 50% | -0.53 | +4.59 | 13 |
| fixed_2r | 1150 | +0.011 | 43% | +12.65 | +1.99 | 13 |
| trail_no_clock | 1150 | +0.259 | 44% | +297.63 | +17.71 | 63 |
| trail_1r | 1150 | +0.184 | 51% | +212.10 | +18.21 | 53 |
| trail_2r | 1150 | +0.332 | 39% | +381.84 | +17.21 | 91 |
| half_then_trail | 1150 | +0.168 | 45% | +193.13 | +9.29 | 63 |
| half_if_weak | 437 | +0.597 | 49% | +261.04 | +17.21 | 26 |

The learning arm alone:

| policy | trades | expectancy (R) | win rate | total R | best trade (R) | still open |
|---|---|---|---|---|---|---|
| as_traded | 117 | +0.077 | 47% | +9.03 | +5.22 | 0 |
| engine_only | 117 | +0.082 | 51% | +9.62 | +4.59 | 2 |
| fixed_2r | 117 | +0.118 | 48% | +13.84 | +1.99 | 1 |
| trail_no_clock | 117 | +0.655 | 57% | +76.67 | +6.75 | 3 |
| trail_1r | 117 | +0.393 | 61% | +46.02 | +6.49 | 2 |
| trail_2r | 117 | +0.886 | 56% | +103.67 | +7.16 | 5 |
| half_then_trail | 117 | +0.547 | 59% | +64.01 | +4.07 | 3 |
| half_if_weak | 117 | +0.780 | 56% | +91.27 | +7.16 | 5 |

By the entry's vote strength (weak below 0.25): does a weak thesis do better taking half at its target?

| thesis | trades | as traded | trail 2R behind | half at 1.5R, then trail | weak takes half, strong trails |
|---|---|---|---|---|---|
| weak | 144 | -0.128 | +0.425 | +0.227 | +0.227 |
| strong | 293 | +0.031 | +0.779 | +0.470 | +0.779 |

By the vote's last reading while open (weak below 0.25): does a weak thesis do better taking half at its target?

| thesis | trades | as traded | trail 2R behind | half at 1.5R, then trail | weak takes half, strong trails |
|---|---|---|---|---|---|
| weak | 10 | +0.018 | +0.461 | +0.581 | - |
| strong | 11 | +0.143 | -0.333 | -0.305 | - |

Sample: 1150 trades. Below about 150 trades no policy difference is evidence; this table shows direction, not proof.
