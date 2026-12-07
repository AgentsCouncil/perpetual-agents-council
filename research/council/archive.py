"""The archive and the time machine: years of public data, each value stamped with the moment it became PUBLIC.

asof(name, t) returns the last value of a series that anyone could have read at time t. A study that asks
"what did we know on 13 March 2020?" gets the inflation of January (published in February), not the inflation of
March (published in April): most backtests skip this and look smarter than they were. Revisions are not modelled:
a monthly series (M2, CPI) is read as later revised, a known and small optimism; the publication delay is the larger
error, and it is modelled.

    series         source (public, no key)                                step   public after
    ex_in, ex_out  CoinMetrics: BTC sent to / taken from exchanges        1d     +1 day
    ex_supply      CoinMetrics: BTC held on exchanges                     1d     +1 day
    hashrate       CoinMetrics                                            1d     +1 day
    miner_usd      CoinMetrics: new coins in USD (the miners' income)     1d     +1 day
    mvrv           CoinMetrics: market value over realized value          1d     +1 day
    stables        DefiLlama: total stablecoin supply in USD              1d     +1 day
    fed_assets     FRED WALCL (Wednesday)                                 1w     +2 days
    tga, rrp       FRED WTREGEN, RRPONTSYD                                1w/1d  +2 / +1 days
    us2y, us10y    FRED DGS2, DGS10                                       1d     +1 day
    dollar         FRED DTWEXBGS (broad dollar)                           1d     +1 day
    cpi            FRED CPIAUCSL (dated the 1st of the month)             1m     +45 days
    m2             FRED M2SL                                              1m     +55 days
    curve          FRED T10Y2Y (10y minus 2y)                             1d     +1 day
    real10y        FRED DFII10 (10y real yield, from 2003)                1d     +1 day
    baa_spread     FRED BAA10Y (corporate credit spread, from 1986)       1d     +1 day
    fed_funds      FRED DFF                                               1d     +1 day
    nfci           FRED NFCI (Chicago financial conditions)               1w     +5 days
    claims         FRED ICSA (initial jobless claims)                     1w     +5 days
    unrate, payrolls  FRED UNRATE, PAYEMS                                 1m     +37 days
    ecb_assets     FRED ECBASSETSW (EUR millions)                         1w     +2 days
    boj_assets     FRED JPNASSETS (100 million yen)                       1m     +40 days
    eurusd, usdjpy FRED DEXUSEU, DEXJPUS                                  1d     +1 day
    spx, ndx, rut  Yahoo ^GSPC (from 1950), ^NDX, ^RUT: daily closes      1d     +1 day
    dxy            Yahoo DX-Y.NYB                                         1d     +1 day
    funding        Binance BTCUSDT perpetual, every 8h (from 2019-09)     8h     at settlement
    fng            alternative.me Fear & Greed (from 2018-02)             1d     +1 day

Everything downloaded is read as numbers only; nothing in it is executed or shown to an AI. Files live in
data/observatory/ (not in git). The live loop does not import this module yet: it feeds studies first.
"""
import bisect
import calendar
import gzip
import json
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "data" / "observatory"
DAY = 86_400_000
HALVINGS = [1354060800000, 1468022400000, 1589155200000, 1713571200000]  # 2012-11-28, 2016-07-09, 2020-05-11, 2024-04-20
NEXT_HALVING_EST = 1838000000000                                           # about April 2028, by the block pace

S = requests.Session()
S.headers["User-Agent"] = "research-client/1.0"

CM = {"ex_in": "FlowInExNtv", "ex_out": "FlowOutExNtv", "ex_supply": "SplyExNtv", "hashrate": "HashRate",
      "miner_usd": "IssTotUSD", "mvrv": "CapMVRVCur", "price_cm": "PriceUSD"}
FRED = {"fed_assets": ("WALCL", 2), "tga": ("WTREGEN", 2), "rrp": ("RRPONTSYD", 1), "us2y": ("DGS2", 1),
        "us10y": ("DGS10", 1), "dollar": ("DTWEXBGS", 1), "cpi": ("CPIAUCSL", 45), "m2": ("M2SL", 55),
        "curve": ("T10Y2Y", 1), "real10y": ("DFII10", 1), "baa_spread": ("BAA10Y", 1), "fed_funds": ("DFF", 1),
        "nfci": ("NFCI", 5), "claims": ("ICSA", 5), "unrate": ("UNRATE", 37), "payrolls": ("PAYEMS", 37),
        "ecb_assets": ("ECBASSETSW", 2), "boj_assets": ("JPNASSETS", 40), "eurusd": ("DEXUSEU", 1),
        "usdjpy": ("DEXJPUS", 1)}
YAHOO = {"spx": "^GSPC", "ndx": "^NDX", "rut": "^RUT", "dxy": "DX-Y.NYB"}


def _day(s: str) -> int:
    return calendar.timegm(time.strptime(s[:10], "%Y-%m-%d")) * 1000


def _save(name: str, rows) -> None:
    DIR.mkdir(parents=True, exist_ok=True)
    with gzip.open(DIR / f"{name}.json.gz", "wt") as f:
        json.dump(rows, f)


def _load(name: str):
    p = DIR / f"{name}.json.gz"
    if not p.exists():
        return None
    with gzip.open(p, "rt") as f:
        return json.load(f)


def _num(x) -> float | None:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if v == v and abs(v) < 1e30 else None


# ------------------------------------------------------------------ downloads (each one fails alone)

def fetch_coinmetrics() -> dict:
    out = {k: [] for k in CM}
    url = "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics"
    params = {"assets": "btc", "metrics": ",".join(CM.values()), "frequency": "1d", "start_time": "2011-01-01",
              "page_size": 10000}
    while url:
        if not url.startswith("https://community-api.coinmetrics.io/"):
            break                                     # a next page somewhere else is never followed
        d = S.get(url, params=params, timeout=60).json()
        for row in d.get("data", []):
            t = _day(row["time"]) + DAY
            for k, m in CM.items():
                v = _num(row.get(m))
                if v is not None:
                    out[k].append((t, v))
        url, params = d.get("next_page_url"), None
        time.sleep(0.5)
    return out


def fetch_fred() -> dict:
    out = {}
    for k, (sid, lag) in FRED.items():
        r = S.get("https://fred.stlouisfed.org/graph/fredgraph.csv", params={"id": sid}, timeout=60)
        rows = []
        for ln in r.text.splitlines()[1:]:
            d, _, v = ln.partition(",")
            v = _num(v)
            if v is not None and len(d) == 10:
                rows.append((_day(d) + lag * DAY, v))
        out[k] = rows
        time.sleep(0.5)
    return out


def fetch_yahoo() -> dict:
    """Daily closes of the indices, stamped the day after (a close is known at the end of its own day)."""
    out = {}
    for k, sym in YAHOO.items():
        r = S.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}",
                  params={"interval": "1d", "period1": -631152000, "period2": int(time.time())},
                  headers={"User-Agent": "council-archive/1.0 (research)"}, timeout=60).json()["chart"]["result"][0]
        closes = r["indicators"]["quote"][0]["close"]
        out[k] = [((int(t) // 86400) * DAY + DAY, v) for t, c in zip(r["timestamp"], closes)
                  if (v := _num(c)) is not None]
        time.sleep(0.5)
    return out


def fetch_stables() -> dict:
    d = S.get("https://stablecoins.llama.fi/stablecoincharts/all", timeout=60).json()
    rows = [(int(x["date"]) * 1000 + DAY, _num((x.get("totalCirculatingUSD") or {}).get("peggedUSD"))) for x in d]
    return {"stables": [r for r in rows if r[1] is not None]}


def fetch_funding() -> dict:
    out, t = [], 1568100000000
    while True:
        r = S.get("https://fapi.binance.com/fapi/v1/fundingRate",
                  params={"symbol": "BTCUSDT", "startTime": t, "limit": 1000}, timeout=30).json()
        if not isinstance(r, list) or not r:
            break
        out += [(int(x["fundingTime"]), float(x["fundingRate"])) for x in r]
        t = int(r[-1]["fundingTime"]) + 1
        if len(r) < 1000:
            break
        time.sleep(0.2)
    return {"funding": out}


def fetch_fng() -> dict:
    d = S.get("https://api.alternative.me/fng/", params={"limit": 0, "format": "json"}, timeout=60).json()["data"]
    return {"fng": sorted((int(x["timestamp"]) * 1000 + DAY, float(x["value"])) for x in d)}


def fetch_btc_1h() -> list[dict]:
    """Bitstamp from 2014 (Binance spot hourly is complete from Sept 2017), then Binance spot. Closed candles only."""
    out, t = [], 1388534400                           # 2014-01-01
    switch = 1505000000                               # 2017-09-10
    while t < switch:
        d = S.get("https://www.bitstamp.net/api/v2/ohlc/btcusd/", params={"step": 3600, "limit": 1000, "start": t},
                  timeout=60).json().get("data", {}).get("ohlc", [])
        if not d:
            break
        out += [{"t": int(x["timestamp"]) * 1000, "o": float(x["open"]), "h": float(x["high"]), "l": float(x["low"]),
                 "c": float(x["close"]), "v": float(x["volume"])} for x in d if int(x["timestamp"]) < switch]
        t = int(d[-1]["timestamp"]) + 3600
        time.sleep(0.25)
    t = switch * 1000
    while True:
        r = S.get("https://api.binance.com/api/v3/klines",
                  params={"symbol": "BTCUSDT", "interval": "1h", "startTime": t, "limit": 1000}, timeout=30).json()
        if not isinstance(r, list) or not r:
            break
        now = time.time() * 1000
        out += [{"t": x[0], "o": float(x[1]), "h": float(x[2]), "l": float(x[3]), "c": float(x[4]), "v": float(x[5])}
                for x in r if x[6] < now]
        t = r[-1][0] + 1
        if len(r) < 1000:
            break
        time.sleep(0.1)
    seen, clean = set(), []
    for c in sorted(out, key=lambda c: c["t"]):       # Bitstamp halted 5-9 Jan 2015: bad hours are kept out
        if c["t"] not in seen and c["h"] >= c["l"] > 0:
            seen.add(c["t"])
            clean.append(c)
    return clean


SOURCES = {"coinmetrics": fetch_coinmetrics, "fred": fetch_fred, "stables": fetch_stables,
           "funding": fetch_funding, "fng": fetch_fng, "yahoo": fetch_yahoo}


def update() -> dict:
    """The daily refresh: every small source again (each one a few requests), and only the new hours of BTC."""
    status = refresh(tuple(SOURCES))
    k = _load("btc_1h")
    if not k:
        status.update(refresh(("btc_1h",)))
        return status
    try:
        t, new = k[-1]["t"] + 3_600_000, []
        while True:
            r = S.get("https://api.binance.com/api/v3/klines",
                      params={"symbol": "BTCUSDT", "interval": "1h", "startTime": t, "limit": 1000}, timeout=30).json()
            if not isinstance(r, list) or not r:
                break
            now = time.time() * 1000
            new += [{"t": x[0], "o": float(x[1]), "h": float(x[2]), "l": float(x[3]), "c": float(x[4]),
                     "v": float(x[5])} for x in r if x[6] < now]
            t = r[-1][0] + 1
            if len(r) < 1000:
                break
            time.sleep(0.1)
        last = k[-1]["t"]
        _save("btc_1h", k + [c for c in new if c["t"] > last and c["h"] >= c["l"] > 0])
        status["btc_1h"] = f"ok +{len(new)}"
    except Exception as e:
        status["btc_1h"] = f"failed: {type(e).__name__}"
    return status


def refresh(only: tuple = ()) -> dict:
    """Downloads what is missing (or the names in `only`, including 'btc_1h'); returns {source: 'ok' or the error}."""
    status = {}
    for name, job in list(SOURCES.items()) + [("btc_1h", fetch_btc_1h)]:
        key = name if name == "btc_1h" else f"src_{name}"
        if (only and name not in only) or (not only and _load(key) is not None):
            continue
        try:
            _save(key, job())
            status[name] = "ok"
        except Exception as e:                        # one source failing never stops the others
            status[name] = f"failed: {type(e).__name__}"
    return status


# ------------------------------------------------------------------ the time machine

class Archive:
    def __init__(self, series: dict | None = None):
        self.s = {}
        if series is None:
            series = {}
            for src in SOURCES:
                series.update(_load(f"src_{src}") or {})
        for name, rows in series.items():
            rows = sorted((int(t), float(v)) for t, v in rows)
            self.s[name] = ([t for t, _ in rows], [v for _, v in rows])

    def asof(self, name: str, t: int) -> float | None:
        ts, vs = self.s.get(name, ([], []))
        i = bisect.bisect_right(ts, t) - 1
        return vs[i] if i >= 0 else None

    def window(self, name: str, t: int, days: float) -> list[float]:
        ts, vs = self.s.get(name, ([], []))
        a, b = bisect.bisect_right(ts, t - days * DAY), bisect.bisect_right(ts, t)
        return vs[a:b]

    def change(self, name: str, t: int, days: float, relative: bool = True) -> float | None:
        now, then = self.asof(name, t), self.asof(name, int(t - days * DAY))
        if now is None or then is None or (relative and then == 0):
            return None
        return now / then - 1 if relative else now - then

    def mean(self, name: str, t: int, days: float) -> float | None:
        w = self.window(name, t, days)
        return sum(w) / len(w) if w else None


def halving_phase(t: int) -> dict:
    last = max((h for h in HALVINGS if h <= t), default=None)
    nxt = next((h for h in HALVINGS if h > t), NEXT_HALVING_EST)
    return {"months_since": None if last is None else (t - last) / DAY / 30.44, "months_to": (nxt - t) / DAY / 30.44}


def btc_1h() -> list[dict]:
    return _load("btc_1h") or []
