"""    PYTHONPATH=. python -X utf8 tools/study_cycle.py [--json out.json]

Study 1 of the macro/cycle programme: the anatomy of BTC's four-year cycles, from the public archive (council/archive.py,
refresh it first). Studies only: nothing here is read by an arm or shown to an agent as a rule.

Per cycle (top = highest daily close in the 2 years after a halving; the 2011 top is the one before the first halving;
bottom = lowest close after the top and before the next top):
    timing        halving -> top, top -> bottom, in days; the US presidential-term year of the top and the bottom
    depth         drawdown top -> bottom; where the bottom sits in the prior cycle's range (Fibonacci retracement)
    realized      realized price = price / MVRV (CoinMetrics): the bottom over it, the days spent under it, the first
                  close under it counted in days before the bottom
    averages      the 200-week and 50-week simple averages at the bottom
    weekly RSI    Wilder RSI of periods 7, 20, 50 and 200 on weekly closes, at the top, at the bottom and its minimum
    supports      the weekly swing lows of each bear market and the nearest reference level under or around them
Then the S&P 500 by year of the presidential term since 1950: return of the year, the midterm-year low and what
followed, and 6/12 months after each midterm election day.

Prices are daily closes (intraday extremes are lower at bottoms and higher at tops). A sample of four or five cycles
is a story, not a law: every number here is a description of a few events.
"""
from __future__ import annotations

import datetime as dt
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from council import archive  # noqa: E402
from council.cyclepanel import *  # noqa: E402,F403
from council.cyclepanel import _r, _maxdd  # noqa: E402

def main() -> dict:
    ar = archive.Archive()
    b = Btc(ar)
    last = b.d[-1]
    now = {"date": str(last[0]), "close": round(last[1]), "realized": _r(last[2], 0),
           "over_realized": _r(last[1] / last[2], 3), **b.weekly_at(last[0]), "term_year": term_year(last[0])}
    return {"now": now, "cycles": cycles(b), "spx": spx_terms(ar)}


if __name__ == "__main__":
    res = main()
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps({k: v for k, v in res.items()}, indent=1, default=str)[:20000])
