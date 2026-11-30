"""BTC's place in its four-year cycle, from public data (council/archive.py): the code of the macro/cycle studies
(tools/study_cycle.py, study_liquidity.py, study_bottoms.py) and the daily panel built from it.

The panel is computed once a day in the ladder's thread (01:00 UTC, after the archive refresh), stored in cycle_panel,
and read as DATA: by the project owner in a private chat, and by the learning arm's Manager when the cycle_panel
experiment is on.
It describes where the price stands and what history did from similar places in three or four cycles. It is never an
order, and it carries no one's opinion of where the cycle goes.
"""
from __future__ import annotations

import bisect
import datetime as dt
import json
import random
import statistics
import time

from . import archive

DAY = archive.DAY
WEEK = 7 * DAY
EPOCH = dt.datetime(1970, 1, 1)
RSI_N = (7, 20, 50, 200)
FIBS = (0.5, 0.618, 0.702, 0.786, 0.85, 0.886)
H = 13                                  # weeks of change and of forward return (liquidity)
LAGS = range(-26, 40, 1)
SPLIT = dt.date(2020, 1, 1)


# ------------------------------------------------------------------ the cycle (study 1)

def election_day(y: int) -> dt.date:
    d = dt.date(y, 11, 2)                       # the first Tuesday after the first Monday is between Nov 2 and Nov 8
    return d + dt.timedelta(days=(1 - d.weekday()) % 7)


def day(t: int) -> dt.date:
    return (EPOCH + dt.timedelta(milliseconds=t)).date()


def term_year(d: dt.date) -> int:
    """1 = the year after a presidential election, 2 = the midterm year, 3 = pre-election, 4 = election year."""
    return (d.year - 1) % 4 + 1 if d.year % 4 else 4


def rsi_series(closes: list[float], n: int) -> list[float | None]:
    out: list[float | None] = [None] * len(closes)
    if len(closes) <= n:
        return out
    gains = [max(0.0, closes[i] - closes[i - 1]) for i in range(1, len(closes))]
    losses = [max(0.0, closes[i - 1] - closes[i]) for i in range(1, len(closes))]
    g, l = sum(gains[:n]) / n, sum(losses[:n]) / n
    for i in range(n, len(closes)):
        if i > n:
            g = (g * (n - 1) + gains[i - 1]) / n
            l = (l * (n - 1) + losses[i - 1]) / n
        out[i] = 100.0 if l == 0 else 100 - 100 / (1 + g / l)
    return out


def sma_series(v: list[float], n: int) -> list[float | None]:
    out, s = [None] * len(v), 0.0
    for i, x in enumerate(v):
        s += x
        if i >= n:
            s -= v[i - n]
        if i >= n - 1:
            out[i] = s / n
    return out


class Btc:
    """Daily closes with the realized price, and weekly closes (Sunday) with their RSIs and averages."""

    def __init__(self, ar: archive.Archive):
        pts, pvs = ar.s["price_cm"]
        mts, mvs = ar.s["mvrv"]
        mv = dict(zip(mts, mvs))
        self.d = [(day(t - DAY), p, p / mv[t] if mv.get(t) else None) for t, p in zip(pts, pvs)]   # (date, close, realized)
        # the realized price comes out a day or two after the close: the last published one stands in for the days
        # still missing at the end (a None there stopped the panel on 2026-11-26/27); history is left as it is
        last = next((i for i in range(len(self.d) - 1, -1, -1) if self.d[i][2]), None)
        if last is not None:
            self.d[last + 1:] = [(d, c, self.d[last][2]) for d, c, _ in self.d[last + 1:]]
        self.w = [r for r in self.d if r[0].weekday() == 6]
        wc = [r[1] for r in self.w]
        self.rsi = {n: rsi_series(wc, n) for n in RSI_N}
        self.sma = {n: sma_series(wc, n) for n in (50, 200)}
        self.wdates = [r[0] for r in self.w]
        self.rsi_d = rsi_series([r[1] for r in self.d], 14)       # the daily RSI(14), for the oversold-day signal below

    def wi(self, d: dt.date) -> int:
        """Index of the last weekly close on or before d."""
        return max(0, bisect.bisect_right(self.wdates, d) - 1)

    def di(self, d: dt.date) -> int:
        return next(i for i, r in enumerate(self.d) if r[0] >= d)

    def weekly_at(self, d: dt.date) -> dict:
        i = self.wi(d)
        return {**{f"rsi{n}": _r(self.rsi[n][i]) for n in RSI_N},
                **{f"sma{n}": _r(self.sma[n][i], 0) for n in (50, 200)}}


def _r(x, n=1):
    return None if x is None else round(x, n)


def cycles(b: Btc) -> list[dict]:
    hv = [day(h) for h in archive.HALVINGS]
    tops = []
    first = [r for r in b.d if r[0] < hv[0]]
    tops.append(max(first, key=lambda r: r[1]))
    for h in hv:
        win = [r for r in b.d if h <= r[0] < h + dt.timedelta(days=730)]
        if win:
            tops.append(max(win, key=lambda r: r[1]))
    out, prev_bottom = [], min((r for r in b.d if r[0] < tops[0][0]), key=lambda r: r[1], default=b.d[0])
    for k, top in enumerate(tops):
        nxt = tops[k + 1][0] if k + 1 < len(tops) else None
        bear = [r for r in b.d if top[0] <= r[0] and (nxt is None or r[0] < nxt)]
        bottom = min(bear, key=lambda r: r[1])
        ongoing = nxt is None
        halving = max((h for h in hv if h <= top[0]), default=None)
        to_bottom = [r for r in bear if r[0] <= bottom[0]]
        under = [r for r in bear if r[2] and r[1] < r[2] and (ongoing or r[0] <= bottom[0] + dt.timedelta(days=365))]
        first_under = next((r for r in to_bottom if r[2] and r[1] < r[2]), None)
        retr = (top[1] - bottom[1]) / (top[1] - prev_bottom[1])
        win_w = [i for i, d in enumerate(b.wdates) if top[0] <= d <= bottom[0] + dt.timedelta(days=90)]
        c = {
            "top": str(top[0]), "top_close": round(top[1]), "bottom": str(bottom[0]), "bottom_close": round(bottom[1], 2),
            "ongoing": ongoing, "prev_bottom": round(prev_bottom[1], 2),
            "halving_to_top_d": (top[0] - halving).days if halving else None,
            "top_to_bottom_d": (bottom[0] - top[0]).days,
            "drawdown": round(bottom[1] / top[1] - 1, 3),
            "retracement_of_prior_range": round(retr, 3),
            "term_year_top": term_year(top[0]), "term_year_bottom": term_year(bottom[0]),
            "bottom_over_realized": _r(bottom[1] / bottom[2], 3) if bottom[2] else None,
            "realized_at_bottom": _r(bottom[2], 0) if bottom[2] else None,
            "days_under_realized": len(under),
            "first_close_under_realized_d_before_bottom": (bottom[0] - first_under[0]).days if first_under else None,
            "min_price_over_realized": _r(min(r[1] / r[2] for r in bear if r[2]), 3),
            "at_top": b.weekly_at(top[0]), "at_bottom": b.weekly_at(bottom[0]),
            "rsi_min_in_bear": {f"rsi{n}": _r(min((b.rsi[n][i] for i in win_w if b.rsi[n][i] is not None), default=None))
                                for n in RSI_N},
            "bottom_over_sma200w": None,
            "fib_levels": {str(f): round(top[1] - f * (top[1] - prev_bottom[1])) for f in FIBS},
            "supports": supports(b, top[0], bottom[0] if not ongoing else b.d[-1][0], prev_bottom[1], top[1]),
        }
        s200 = c["at_bottom"]["sma200"]
        c["bottom_over_sma200w"] = _r(bottom[1] / s200, 3) if s200 else None
        out.append(c)
        prev_bottom = bottom
    return out


def supports(b: Btc, a: dt.date, z: dt.date, lo: float, hi: float) -> list[dict]:
    """Weekly swing lows (lowest close within 4 weeks each side) of a bear, each with the reference levels near it."""
    idx = [i for i, d in enumerate(b.wdates) if a <= d <= z + dt.timedelta(days=60)]
    out = []
    for i in idx:
        c = b.w[i][1]
        side = [b.w[j][1] for j in range(max(0, i - 4), min(len(b.w), i + 5)) if j != i]
        if not side or c >= min(side):
            continue
        refs = {"realized": b.w[i][2], "sma200w": b.sma[200][i], "sma50w": b.sma[50][i]}
        refs.update({f"fib{f}": hi - f * (hi - lo) for f in FIBS})
        near = sorted(((k, c / v - 1) for k, v in refs.items() if v), key=lambda kv: abs(kv[1]))[:3]
        bounce = max(r[1] for r in b.w[i:i + 9]) / c - 1
        out.append({"date": str(b.wdates[i]), "close": round(c), "dd_from_top": round(c / hi - 1, 3),
                    "bounce_8w": round(bounce, 3), "near": [(k, round(d, 3)) for k, d in near],
                    "rsi7": _r(b.rsi[7][i]), "rsi20": _r(b.rsi[20][i])})
    return out


def spx_terms(ar: archive.Archive) -> dict:
    ts, vs = ar.s["spx"]
    d = [(day(t - DAY), v) for t, v in zip(ts, vs)]
    years = sorted({x[0].year for x in d})
    by_year = {}
    for y in years:
        yr = [x for x in d if x[0].year == y]
        prev = [x for x in d if x[0].year == y - 1]
        if not prev or len(yr) < 240:
            continue
        by_year[y] = {"ret": yr[-1][1] / prev[-1][1] - 1, "maxdd": _maxdd([prev[-1]] + yr),
                      "low": min(yr, key=lambda x: x[1])[0]}
    term = {}
    for k in (1, 2, 3, 4):
        r = [v["ret"] for y, v in by_year.items() if term_year(dt.date(y, 6, 1)) == k]
        dd = [v["maxdd"] for y, v in by_year.items() if term_year(dt.date(y, 6, 1)) == k]
        term[k] = {"n": len(r), "mean": round(statistics.mean(r), 3), "median": round(statistics.median(r), 3),
                   "up": round(sum(x > 0 for x in r) / len(r), 2), "mean_maxdd": round(statistics.mean(dd), 3)}
    mids = []
    for y in range(1954, 2027, 4):                     # the midterm years (1950 has no prior year in the data)
        if y not in by_year and y != 2026:
            continue
        low = by_year[y]["low"] if y in by_year else min((x for x in d if x[0].year == y), key=lambda x: x[1])[0]
        li = next(i for i, x in enumerate(d) if x[0] == low)
        ed = election_day(y)
        ei = next((i for i, x in enumerate(d) if x[0] >= ed), None)
        fwd = lambda i, n: round(d[i + n][1] / d[i][1] - 1, 3) if i is not None and i + n < len(d) else None
        mids.append({"year": y, "low": str(low), "maxdd": round(_maxdd([x for x in d if x[0].year == y]), 3),
                     "low_to_12m": fwd(li, 252), "election_to_6m": fwd(ei, 126), "election_to_12m": fwd(ei, 252)})
    return {"by_term_year": term, "midterms": mids}


def _maxdd(rows) -> float:
    peak, dd = rows[0][1], 0.0
    for _, v in rows:
        peak = max(peak, v)
        dd = min(dd, v / peak - 1)
    return dd


# ------------------------------------------------------------------ liquidity (study 2)

def weekly(ar: archive.Archive) -> list[dict]:
    """One row per Sunday from 2013: BTC's close and each driver as known at the end of that Sunday."""
    ts, _ = ar.s["price_cm"]
    t0 = next(t for t in ts if day(t - DAY) >= dt.date(2013, 1, 6) and day(t - DAY).weekday() == 6)
    rows, t = [], t0
    last = ts[-1]
    while t <= last:
        a = lambda k: ar.asof(k, t)
        r = {"t": t, "date": day(t - DAY), "btc": a("price_cm")}
        fa, tga, rrp = a("fed_assets"), a("tga"), a("rrp")
        ecb, eur, boj, jpy = a("ecb_assets"), a("eurusd"), a("boj_assets"), a("usdjpy")
        r["fed_net"] = fa / 1000 - tga / 1000 - (rrp or 0) if fa and tga else None
        r["global_liq"] = (r["fed_net"] + ecb * eur / 1000 + boj * 0.1 / jpy
                           if r["fed_net"] and ecb and eur and boj and jpy else None)
        for k in ("stables", "m2", "dxy", "real10y", "baa_spread", "nfci", "spx"):
            r[k] = a(k)
        rows.append(r)
        t += WEEK
    return rows


DRIVERS = {"global_liq": "rel", "fed_net": "rel", "stables": "rel", "m2": "rel", "dxy": "rel",
           "real10y": "abs", "baa_spread": "abs", "nfci": "level", "spx": "rel"}


def feature(rows, k, i) -> float | None:
    mode = DRIVERS[k]
    now = rows[i][k]
    if now is None:
        return None
    if mode == "level":
        return now
    if i < H or rows[i - H][k] is None:
        return None
    then = rows[i - H][k]
    return (now / then - 1 if then else None) if mode == "rel" else now - then


def fwd(rows, i) -> float | None:
    return rows[i + H]["btc"] / rows[i]["btc"] - 1 if i + H < len(rows) else None


def corr(xs, ys) -> float | None:
    pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
    if len(pairs) < 30:
        return None
    a, b = zip(*pairs)
    try:
        return statistics.correlation(a, b)
    except statistics.StatisticsError:
        return None


def lagged(feat, ret, lag, keep) -> float | None:
    xs, ys = [], []
    for i in range(len(feat)):
        j = i + lag
        if 0 <= j < len(ret) and keep(i):
            xs.append(feat[i])
            ys.append(ret[j])
    return corr(xs, ys)


def placebo(feat, ret, lag, keep, n=200, seed=7) -> list[float]:
    rnd, out, L = random.Random(seed), [], len(feat)
    for _ in range(n):
        s = rnd.randint(52, min(6 * 52, L - 52))
        sh = feat[s:] + feat[:s]
        c = lagged(sh, ret, lag, keep)
        if c is not None:
            out.append(abs(c))
    return out


def quartiles(feat, ret, keep) -> list[dict]:
    pairs = sorted((f, r) for i, (f, r) in enumerate(zip(feat, ret)) if f is not None and r is not None and keep(i))
    if len(pairs) < 40:
        return []
    q = len(pairs) // 4
    out = []
    for k in range(4):
        part = pairs[k * q:(k + 1) * q if k < 3 else len(pairs)]
        rs = [r for _, r in part]
        out.append({"q": k + 1, "driver_from": round(part[0][0], 4), "driver_to": round(part[-1][0], 4),
                    "btc_fwd13w_mean": round(statistics.mean(rs), 3), "median": round(statistics.median(rs), 3),
                    "up": round(sum(r > 0 for r in rs) / len(rs), 2), "n": len(rs)})
    return out


# ------------------------------------------------------------------ bottoms and shorts (studies 4 and 5)

def ts_of(d: dt.date) -> int:
    return int((dt.datetime(d.year, d.month, d.day) - EPOCH).total_seconds() * 1000) + DAY   # public at day's end


def daily_table(ar: archive.Archive, b: Btc) -> list[dict]:
    """One row per day from 2013 with every signal's inputs, read point in time."""
    hs = sma_series([ar.asof("hashrate", ts_of(r[0])) or 0 for r in b.d], 30)
    hl = sma_series([ar.asof("hashrate", ts_of(r[0])) or 0 for r in b.d], 60)
    wk = weekly(ar)
    wk_dates = [w["date"] for w in wk]
    liq = {w["date"]: feature(wk, "global_liq", i) for i, w in enumerate(wk)}
    dxy = {w["date"]: feature(wk, "dxy", i) for i, w in enumerate(wk)}
    rows, ath, ath_d = [], 0.0, None
    wi = 0
    for i, (d, p, rp) in enumerate(b.d):
        if p > ath:
            ath, ath_d = p, d
        if d < dt.date(2013, 1, 1):
            continue
        while wi + 1 < len(wk_dates) and wk_dates[wi + 1] <= d:
            wi += 1
        t = ts_of(d)
        w = b.wi(d)
        fund = ar.window("funding", t, 7)
        exs_now, exs_then = ar.asof("ex_supply", t), ar.asof("ex_supply", t - 30 * DAY)
        rows.append({
            "i": i, "date": d, "price": p, "rp": rp, "dd": p / ath - 1, "since_top": (d - ath_d).days,
            "rsi200": b.rsi[200][w], "rsi50": b.rsi[50][w], "rsi20": b.rsi[20][w], "rsi7": b.rsi[7][w],
            "rsi14d_min10": min((x for x in b.rsi_d[max(0, i - 9):i + 1] if x is not None), default=None),
            "hash_cap": hs[i] is not None and hl[i] is not None and hs[i] < hl[i],
            "funding7": statistics.fmean(fund) if fund else None,
            "fng": ar.asof("fng", t) if t > ts_of(dt.date(2018, 2, 3)) else None,
            "ex_supply_30d": exs_now / exs_then - 1 if exs_now and exs_then else None,
            "liq13": liq.get(wk_dates[wi]), "dxy13": dxy.get(wk_dates[wi]),
        })
    return rows


SIGNALS = {
    "under_realized": lambda r: r["rp"] is not None and r["price"] < r["rp"],
    "rsi200w<=52": lambda r: r["rsi200"] is not None and r["rsi200"] <= 52,
    "rsi50w<=46.5": lambda r: r["rsi50"] is not None and r["rsi50"] <= 46.5,
    "rsi20w<=37": lambda r: r["rsi20"] is not None and r["rsi20"] <= 37,
    "rsi7w<=20": lambda r: r["rsi7"] is not None and r["rsi7"] <= 20,
    # 2026-11-27 study (Binance spot from 2017): 7 episodes; 90 days later up in 5 of 6, but a lower close came within
    # 30 days in 4 of 7 (-3% to -43%): a turn in time, rarely the low of the day it fires
    "rsi14d<=20 (10d)": lambda r: r["rsi14d_min10"] is not None and r["rsi14d_min10"] <= 20,
    "drawdown>=70%": lambda r: r["dd"] <= -0.70,
    "330d+ since top": lambda r: r["since_top"] >= 330,
    "hash capitulation": lambda r: r["hash_cap"],
    "funding<0 (7d)": lambda r: r["funding7"] is not None and r["funding7"] < 0,
    "fear<=15": lambda r: r["fng"] is not None and r["fng"] <= 15,
    "liquidity 13w up": lambda r: r["liq13"] is not None and r["liq13"] > 0,
    "dollar 13w down": lambda r: r["dxy13"] is not None and r["dxy13"] < 0,
}
COMBOS = {
    "under_realized + rsi50w<=46.5": ("under_realized", "rsi50w<=46.5"),
    "under_realized + 330d+": ("under_realized", "330d+ since top"),
    "rsi200w<=52 + rsi50w<=46.5 + 330d+": ("rsi200w<=52", "rsi50w<=46.5", "330d+ since top"),
    "under_realized + rsi200w<=52 + 330d+": ("under_realized", "rsi200w<=52", "330d+ since top"),
    "under_realized + liquidity 13w up": ("under_realized", "liquidity 13w up"),
    "under_realized + dollar 13w down": ("under_realized", "dollar 13w down"),
}


def judge(rows, b: Btc, bottoms: list[dt.date], test) -> dict:
    closes = [r[1] for r in b.d]
    hit = [r for r in rows if test(r)]
    done = [r for r in hit if r["i"] + 365 < len(closes)]
    if not hit:
        return {"days": 0}
    near = sum(1 for r in hit if any(abs((r["date"] - x).days) <= 90 for x in bottoms))
    caught = [x for x in bottoms if any(abs((r["date"] - x).days) <= 90 for r in hit)]
    pain = [min(closes[r["i"]:r["i"] + 366]) / r["price"] - 1 for r in done]
    ret = [closes[r["i"] + 365] / r["price"] - 1 for r in done]
    first = {str(x): next(((r["date"] - x).days for r in hit if abs((r["date"] - x).days) <= 400), None) for x in bottoms}
    return {"days": len(hit), "near_bottom_share": round(near / len(hit), 2), "bottoms_caught": len(caught),
            "first_day_vs_bottom": first,
            "further_fall_median": round(statistics.median(pain), 3) if pain else None,
            "further_fall_worst": round(min(pain), 3) if pain else None,
            "ret_1y_median": round(statistics.median(ret), 3) if ret else None,
            "up_1y": round(sum(x > 0 for x in ret) / len(ret), 2) if ret else None,
            "today": bool(test(rows[-1]))}


def shorts(rows, b: Btc, cyc: list[dict]) -> dict:
    closes = [r[1] for r in b.d]
    bears = []
    for c in cyc:
        a = dt.date.fromisoformat(c["top"])
        z = dt.date.fromisoformat(c["bottom"]) + dt.timedelta(days=180) if not c["ongoing"] else rows[-1]["date"]
        if a >= dt.date(2013, 1, 1):
            bears.append((a, z))
    res = []
    for r in rows:
        if not any(a <= r["date"] <= z for a, z in bears) or r["i"] + 28 >= len(closes) or not r["rp"]:
            continue
        win = closes[r["i"] + 1:r["i"] + 29]
        res.append({"ratio": r["price"] / r["rp"], "since": r["since_top"], "dd": r["dd"],
                    "pnl": 1 - closes[r["i"] + 28] / r["price"], "squeeze": max(win) / r["price"] - 1})

    def cut(name, key, edges):
        out = []
        for lo, hi in edges:
            part = [x for x in res if lo <= key(x) < hi]
            if len(part) < 20:
                continue
            out.append({"bucket": f"{lo}-{hi}", "days": len(part),
                        "short_28d_mean": round(statistics.mean(x["pnl"] for x in part), 3),
                        "short_28d_median": round(statistics.median(x["pnl"] for x in part), 3),
                        "short_wins": round(sum(x["pnl"] > 0 for x in part) / len(part), 2),
                        "squeeze_20pct": round(sum(x["squeeze"] >= 0.20 for x in part) / len(part), 2),
                        "squeeze_10pct": round(sum(x["squeeze"] >= 0.10 for x in part) / len(part), 2)})
        return {name: out}

    out = {}
    out.update(cut("by_price_over_realized", lambda x: x["ratio"],
                   [(0, 0.8), (0.8, 1.0), (1.0, 1.2), (1.2, 1.5), (1.5, 2.0), (2.0, 9)]))
    out.update(cut("by_days_since_top", lambda x: x["since"],
                   [(0, 90), (90, 180), (180, 270), (270, 360), (360, 450), (450, 900)]))
    out.update(cut("by_drawdown", lambda x: -x["dd"],
                   [(0, 0.3), (0.3, 0.5), (0.5, 0.65), (0.65, 0.8), (0.8, 1)]))
    return out


# ------------------------------------------------------------------ size by phase (phase 3, tools/study_phase_sizing.py)
# Each side's 28-day result by days since the top and by price over realized price, from every bear market so far: a
# side that earned more than EDGE a trade keeps its size, within +-EDGE it is halved, below -EDGE it is quartered (the
# worse of the two cells). Walk-forward, built only on earlier bears, it raised the shorts' result per unit of risk in
# each of 2018, 2022 and 2025-26, and the longs' in two of three.

EDGE, HALF, LOW = 0.02, 0.5, 0.25
DAYS = [(0, 90), (90, 180), (180, 270), (270, 360), (360, 450), (450, 900)]
RATIO = [(0, 0.8), (0.8, 1.0), (1.0, 1.2), (1.2, 1.5), (1.5, 2.0), (2.0, 99)]


def cell(edges, x):
    return next((e for e in edges if e[0] <= x < e[1]), None)


def samples(rows, b, a, z):
    closes = [r[1] for r in b.d]
    out = []
    for r in rows:
        if a <= r["date"] <= z and r["i"] + 28 < len(closes) and r["rp"]:
            p, q = r["price"], closes[r["i"] + 28]
            win = closes[r["i"] + 1:r["i"] + 29]
            out.append({"days": cell(DAYS, r["since_top"]), "ratio": cell(RATIO, p / r["rp"]),
                        "SHORT": (1 - q / p, max(win) / p - 1 >= 0.20), "LONG": (q / p - 1, min(win) / p - 1 <= -0.20)})
    return out


def mult(table, side, s) -> float:
    ms = []
    for key in ("days", "ratio"):
        v = table.get((side, key, s[key]))
        if v is None:
            continue
        ms.append(1.0 if v > EDGE else HALF if v > -EDGE else LOW)
    return min(ms) if ms else HALF


def build(train) -> dict:
    t = {}
    for side in ("SHORT", "LONG"):
        for key in ("days", "ratio"):
            for c in {s[key] for s in train}:
                xs = [s[side][0] for s in train if s[key] == c]
                if len(xs) >= 20:
                    t[(side, key, c)] = statistics.mean(xs)
    return t


def phase_size(rows, b, cyc) -> dict:
    train = []
    for c in cyc:
        if c["top"] < "2013":
            continue
        a = dt.date.fromisoformat(c["top"])
        z = rows[-1]["date"] if c["ongoing"] else dt.date.fromisoformat(c["bottom"]) + dt.timedelta(days=180)
        train += samples(rows, b, a, z)
    table = build(train)
    now = rows[-1]
    s = {"days": cell(DAYS, now["since_top"]), "ratio": cell(RATIO, now["price"] / now["rp"])}
    return {side: mult(table, side, s) for side in ("SHORT", "LONG")}


# ------------------------------------------------------------------ the daily panel

def _bucket(rows: list[dict], x: float) -> dict | None:
    for r in rows:
        lo, hi = (float(v) for v in r["bucket"].split("-"))
        if lo <= x < hi:
            return dict(r)
    return None


def _brief(j: dict) -> dict:
    return {k: j[k] for k in ("near_bottom_share", "bottoms_caught", "further_fall_median", "further_fall_worst")}


def read(ar: "archive.Archive | None" = None) -> dict:
    """Today's panel. Pure given the archive: the same code reads any past day."""
    ar = ar or archive.Archive()
    b = Btc(ar)
    cyc = cycles(b)
    cur, done = cyc[-1], [c for c in cyc if not c["ongoing"] and c["top"] >= "2013"]
    bottoms = [dt.date.fromisoformat(c["bottom"]) for c in done]
    rows = daily_table(ar, b)
    now = rows[-1]
    d, price, rp = b.d[-1]
    # the realized price is published a day or two after the close: a missing one stopped the panel on 2026-11-26/27,
    # so the last published one stands in (it moves a fraction of a percent a day)
    rp = rp or next((r[2] for r in reversed(b.d) if r[2]), None) or price
    top = dt.date.fromisoformat(cur["top"])
    lo = cur["prev_bottom"]
    tests = dict(SIGNALS)
    tests.update({name: (lambda r, parts=parts: all(SIGNALS[p](r) for p in parts)) for name, parts in COMBOS.items()})
    on = {name: _brief(judge(rows, b, bottoms, test)) for name, test in tests.items() if test(now)}
    sh = shorts(rows, b, cyc)
    wk = weekly(ar)
    ret = [fwd(wk, i) for i in range(len(wk))]
    macro = {}
    for k in ("global_liq", "dxy"):
        feat = [feature(wk, k, i) for i in range(len(wk))]
        q = quartiles(feat, ret, lambda i: True)
        x = feat[-1]
        hit = next((r for r in q if x is not None and r["driver_from"] <= x <= r["driver_to"]), None)
        if hit is None and q and x is not None:
            hit = q[0] if x < q[0]["driver_from"] else q[-1]
        macro[k] = {"change_13w": None if x is None else round(x, 4),
                    "history_quartile": hit and {"q": hit["q"], "btc_next_13w_mean": hit["btc_fwd13w_mean"],
                                                 "btc_next_13w_up": hit["up"]}}
    mid = election_day(d.year if d.year % 2 == 0 else d.year - 1)
    return {
        "date": str(d), "btc": round(price), "realized_price": round(rp), "price_over_realized": round(price / rp, 3),
        "cycle_top": {"date": cur["top"], "close": cur["top_close"]}, "days_since_top": (d - top).days,
        "drawdown_from_top": round(price / cur["top_close"] - 1, 3),
        "retracement_of_prior_cycle": round((cur["top_close"] - price) / (cur["top_close"] - lo), 3),
        "fib_levels_of_prior_cycle": {str(f): round(cur["top_close"] - f * (cur["top_close"] - lo)) for f in FIBS[1:5]},
        "weekly": b.weekly_at(d),
        "past_cycles": [{"top": c["top"], "days_top_to_bottom": c["top_to_bottom_d"], "drawdown": c["drawdown"],
                         "bottom_over_realized": c["bottom_over_realized"],
                         "retracement": c["retracement_of_prior_range"],
                         "first_close_under_realized_days_before_bottom": c["first_close_under_realized_d_before_bottom"]}
                        for c in done],
        "bottom_signals_on_today": on,
        "short_28d_history_here": {
            "price_over_realized": _bucket(sh["by_price_over_realized"], price / rp),
            "days_since_top": _bucket(sh["by_days_since_top"], (d - top).days),
            "drawdown": _bucket(sh["by_drawdown"], -(price / cur["top_close"] - 1))},
        "macro_13w": macro,
        "phase_size": phase_size(rows, b, cyc),
        "us_term": {"year_of_term": term_year(d), "days_since_midterm_election": (d - mid).days if d >= mid else None},
        "note": "history of 3-4 cycles: a description of few events, not a rule",
    }


def _table(db) -> None:
    db.execute("CREATE TABLE IF NOT EXISTS cycle_panel (day TEXT PRIMARY KEY, ts INTEGER, payload TEXT)")


def store(db, now: int, ar: "archive.Archive | None" = None) -> dict:
    st = read(ar)
    _table(db)
    db.execute("INSERT OR REPLACE INTO cycle_panel VALUES (?,?,?)",
               (time.strftime("%Y-%m-%d", time.gmtime(now / 1000)), now, json.dumps(st, default=str)))
    db.commit()
    _cache.clear()
    return st


_cache: dict = {}


def latest(db, now: int | None = None) -> dict:
    """The last stored panel (at most 3 days old), cached for the hour: the board never computes it."""
    key = (now or 0) // 3_600_000
    if key in _cache:
        return _cache[key]
    _table(db)
    row = db.execute("SELECT ts, payload FROM cycle_panel ORDER BY day DESC LIMIT 1").fetchone()
    st = json.loads(row[1]) if row and (now is None or now - row[0] <= 3 * DAY) else {}
    _cache.clear()
    _cache[key] = st
    return st


def for_manager(st: dict) -> dict:
    """The panel trimmed for the Manager's view: the numbers, none of the prose."""
    if not st:
        return {}
    keep = ("date", "btc", "realized_price", "price_over_realized", "days_since_top", "drawdown_from_top",
            "retracement_of_prior_cycle", "fib_levels_of_prior_cycle", "weekly", "past_cycles",
            "bottom_signals_on_today", "short_28d_history_here", "macro_13w", "phase_size", "us_term", "note")
    out = {k: st[k] for k in keep if k in st}
    out["past_cycles"] = [{k: v for k, v in c.items() if k != "top"} for c in out.get("past_cycles", [])]
    out["short_28d_history_here"] = {k: v and {x: v[x] for x in ("bucket", "short_wins", "short_28d_mean", "squeeze_20pct")}
                                     for k, v in out.get("short_28d_history_here", {}).items()}
    out.get("weekly", {}).pop("sma50", None)
    return out
