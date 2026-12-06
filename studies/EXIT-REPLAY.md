# Exit replay

The same real board entries, replayed on 5-minute candles under each pre-listed exit policy (see `council/replay.py`). R = result / risk at the initial stop, net of fees, without funding. Each policy counts as a trial for multiple-testing discounts.

| policy | trades | expectancy (R) | win rate | total R | best trade (R) | still open |
|---|---|---|---|---|---|---|
| as_traded | 1080 | -0.028 | 45% | -30.29 | +8.13 | 0 |
| engine_only | 1080 | +0.004 | 51% | +4.18 | +4.59 | 11 |
| fixed_2r | 1080 | +0.017 | 43% | +18.77 | +1.99 | 13 |
| trail_no_clock | 1080 | +0.298 | 45% | +322.16 | +17.71 | 36 |
| trail_1r | 1080 | +0.209 | 52% | +225.41 | +18.21 | 17 |
| trail_2r | 1080 | +0.390 | 40% | +421.37 | +17.21 | 72 |
| half_then_trail | 1080 | +0.198 | 46% | +214.36 | +9.29 | 36 |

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

Sample: 1080 trades. Below about 150 trades no policy difference is evidence; this table shows direction, not proof.
