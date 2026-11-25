"""    PYTHONPATH=. python -X utf8 tools/study_phase_sizing.py

Phase 3 of the macro/cycle programme, before any experiment: would sizing shorts and longs by the bear market's phase
have helped, judged walk-forward? For each bear market (2018, 2022, 2025-26), the table of 28-day outcomes by phase is
built ONLY from the bear markets before it, turned into a size multiplier, and applied to the next one:

    mult = 1.0 where the side earned more than +EDGE on average, HALF where it was within +-EDGE, LOW where it lost more
    than EDGE; the phase is the cell of days since the top and price over realized price (the worse of the two).

Compared with flat size on the same days: the result per unit of risk taken, and the share of the risk that sat
through a 20% move against it. A 28-day hold on daily closes stands in for a trade: the council's trades are shorter and
have stops, so this measures the phase, not the council.
"""
from __future__ import annotations

import datetime as dt
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from council import archive  # noqa: E402
from council.cyclepanel import Btc, cycles, daily_table, samples, build, mult, cell, DAYS, RATIO  # noqa: E402

def main():
    ar = archive.Archive()
    b = Btc(ar)
    rows = daily_table(ar, b)
    bears = []
    for c in cycles(b):
        if c["top"] < "2013":
            continue
        a = dt.date.fromisoformat(c["top"])
        z = rows[-1]["date"] if c["ongoing"] else dt.date.fromisoformat(c["bottom"]) + dt.timedelta(days=180)
        bears.append((c["top"][:4], samples(rows, b, a, z)))
    for k in range(1, len(bears)):
        table = build([s for _, ss in bears[:k] for s in ss])
        name, test = bears[k]
        print(f"\n== bear from {name}: rule from {', '.join(n for n, _ in bears[:k])}  ({len(test)} days)")
        for side in ("SHORT", "LONG"):
            flat = statistics.mean(s[side][0] for s in test)
            w = [mult(table, side, s) for s in test]
            sized = sum(m * s[side][0] for m, s in zip(w, test)) / sum(w)
            pain_flat = sum(s[side][1] for s in test) / len(test)
            pain_sized = sum(m * s[side][1] for m, s in zip(w, test)) / sum(w)
            print(f"  {side:5s} flat {flat:+.1%} a unit, squeezed {pain_flat:.0%} | by phase {sized:+.1%} a unit, "
                  f"squeezed {pain_sized:.0%} | average size {statistics.mean(w):.2f}")
    table = build([s for _, ss in bears[:-1] for s in ss] + bears[-1][1])
    now = rows[-1]
    s = {"days": cell(DAYS, now["since_top"]), "ratio": cell(RATIO, now["price"] / now["rp"])}
    print(f"\nToday ({now['date']}, {now['since_top']} days, {now['price'] / now['rp']:.2f}x realized), all bears so far: "
          f"SHORT x{mult(table, 'SHORT', s)}, LONG x{mult(table, 'LONG', s)}")
    for side in ("SHORT", "LONG"):
        print(f"  {side}: " + ", ".join(f"{k} {c}: {table.get((side, k, c), float('nan')):+.1%}" for k, c in s.items()))


if __name__ == "__main__":
    main()
