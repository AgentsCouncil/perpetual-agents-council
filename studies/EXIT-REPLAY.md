# Exit replay

The same real board entries, replayed on 5-minute candles under each pre-listed exit policy (see `council/replay.py`). R = result / risk at the initial stop, net of fees, without funding. Each policy counts as a trial for multiple-testing discounts.

| policy | trades | expectancy (R) | win rate | total R | best trade (R) | still open |
|---|---|---|---|---|---|---|
| as_traded | 1050 | -0.033 | 45% | -34.62 | +8.13 | 0 |
| engine_only | 1050 | +0.000 | 50% | +0.10 | +4.59 | 0 |
| fixed_2r | 1050 | +0.011 | 43% | +11.18 | +1.99 | 1 |
| trail_no_clock | 1050 | +0.299 | 44% | +313.61 | +17.71 | 15 |
| trail_1r | 1050 | +0.213 | 52% | +223.97 | +18.21 | 2 |
| trail_2r | 1050 | +0.389 | 40% | +408.11 | +17.21 | 48 |
| half_then_trail | 1050 | +0.198 | 46% | +207.92 | +9.29 | 15 |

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

Sample: 1050 trades. Below about 150 trades no policy difference is evidence; this table shows direction, not proof.
