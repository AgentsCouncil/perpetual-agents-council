"""    PYTHONPATH=. python -X utf8 tools/study_liquidity.py [--json out.json]

Study 2 of the macro/cycle programme: does liquidity lead BTC, and by how much? Weekly (Sunday closes), every value read
as it was public that day (council/archive.py asof, publication delays included). Studies only.

    global_liq   Fed net liquidity (balance sheet - Treasury account - reverse repo) + ECB and BoJ balance sheets in USD,
                 billions. China's central bank is missing (no free daily or weekly source): a known hole.
    fed_net      the Fed part alone
    stables      the stablecoin supply (DefiLlama, from 2017-12)
    m2           US M2 (monthly, 55 days late)
    dxy          the dollar index (falling dollar = easier money)
    real10y      the 10-year real yield (falling = easier)
    baa_spread   corporate credit spread (falling = risk appetite)
    nfci         Chicago financial conditions (lower = looser; read as a level)
    spx          the S&P 500 (risk assets in general)

For each driver: the correlation of its 13-week change at week t with BTC's 13-week return starting at t + lag
(lag > 0: the driver leads). Weekly windows overlap, so a raw correlation looks better than it is: each one is set
against a placebo (the driver's series shifted in time by 1-6 years, 200 times, which keeps its own rhythm but breaks
any link to BTC). The best lag is chosen on 2013-2019 and only judged on 2020-2026, out of sample.
"""
from __future__ import annotations

import datetime as dt
import json
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from council import archive  # noqa: E402
from council.cyclepanel import *  # noqa: E402,F403

def main() -> dict:
    ar = archive.Archive()
    rows = weekly(ar)
    ret = [fwd(rows, i) for i in range(len(rows))]
    is_in = lambda i: rows[i]["date"] < SPLIT - dt.timedelta(weeks=H)        # its forward window ends before the split
    is_out = lambda i: rows[i]["date"] >= SPLIT
    out = {"weeks": len(rows), "from": str(rows[0]["date"]), "to": str(rows[-1]["date"]), "drivers": {}}
    for k in DRIVERS:
        feat = [feature(rows, k, i) for i in range(len(rows))]
        curve_in = {lag: lagged(feat, ret, lag, is_in) for lag in LAGS}
        good = {l: c for l, c in curve_in.items() if c is not None and l >= 0}
        if not good:
            out["drivers"][k] = {"note": "too little data in sample"}
            continue
        best = max(good, key=lambda l: abs(good[l]))
        c_out = lagged(feat, ret, best, is_out)
        c_out0 = lagged(feat, ret, 0, is_out)
        pl_in = placebo(feat, ret, best, is_in)
        pl_out = placebo(feat, ret, best, is_out)
        p = lambda c, pl: round(sum(x >= abs(c) for x in pl) / len(pl), 3) if c is not None and pl else None
        out["drivers"][k] = {
            "best_lag_weeks_in_sample": best, "corr_in": round(good[best], 3), "p_placebo_in": p(good[best], pl_in),
            "corr_out_same_lag": None if c_out is None else round(c_out, 3), "p_placebo_out": p(c_out, pl_out),
            "corr_out_lag0": None if c_out0 is None else round(c_out0, 3),
            "curve_in": {l: round(c, 3) for l, c in curve_in.items() if c is not None and l % 4 == 0},
            "quartiles_in": quartiles(feat, ret, is_in), "quartiles_out": quartiles(feat, ret, is_out),
            "now": None if feat[-1] is None else round(feat[-1], 4),
        }
    return out


if __name__ == "__main__":
    res = main()
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(res, indent=1, default=str))
    for k, v in res["drivers"].items():
        print(k, {x: y for x, y in v.items() if x not in ("curve_in", "quartiles_in", "quartiles_out")})
