"""    PYTHONPATH=. python -X utf8 tools/study_bottoms.py [--json out.json]

Studies 4 and 5 of the macro/cycle programme, from the public archive (refresh it first). Studies only.

Study 4, bottom signatures. Each day from 2013, each signal below either holds or not, read as it was public that day.
For each signal: on how many days it held, how many of them fell within 90 days of a cycle's lowest close (2015-01,
2018-12, 2022-11), how much further the price fell in the next year (the pain of acting on it), and what it returned
after one year. Three bottoms: a description of three events, not a law.

Study 5, when shorting stops paying. Each day of the bear markets (from the top to 180 days after the bottom, and the
current one so far), a 28-day short is held at the close: what it earned and how far price went against it first (a
squeeze of 20% or more takes out a 5x short). Split by where the price was against its realized price and by days
since the top.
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

def main() -> dict:
    ar = archive.Archive()
    b = Btc(ar)
    cyc = cycles(b)
    bottoms = [dt.date.fromisoformat(c["bottom"]) for c in cyc if not c["ongoing"] and c["bottom"] >= "2013"]
    rows = daily_table(ar, b)
    sig = {k: judge(rows, b, bottoms, f) for k, f in SIGNALS.items()}
    for k, parts in COMBOS.items():
        sig[k] = judge(rows, b, bottoms, lambda r, parts=parts: all(SIGNALS[p](r) for p in parts))
    last = rows[-1]
    now = {k: (round(v, 4) if isinstance(v, float) else v) for k, v in last.items() if k != "i"}
    return {"bottoms": [str(x) for x in bottoms], "now": now, "signals": sig, "shorts": shorts(rows, b, cyc)}


if __name__ == "__main__":
    res = main()
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(res, indent=1, default=str))
    print("bottoms", res["bottoms"]); print("now", res["now"])
    for k, v in res["signals"].items():
        print(f"{k:40s}", v)
    for k, v in res["shorts"].items():
        print("==", k)
        for x in v:
            print("  ", x)
