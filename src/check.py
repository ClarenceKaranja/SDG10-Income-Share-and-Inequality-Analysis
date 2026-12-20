"""Check the published figures against the raw files, without using build.py.

Run:  python src/check.py
"""
import statistics
import sys

from checklib import claims, expect, finish, headline, opening, points_match, read


def main():
    """Run every check."""
    head, data = opening()
    low, high, top = (read(c) for c in ("SI.DST.FRST.20", "SI.DST.05TH.20", "SI.DST.10TH.10"))
    points_match(data, {"low": (low, 1), "top": (top, 1)})
    now = {c: max(y for y in top[c]) for c in data["countries"] if top.get(c) and max(top[c]) >= 2015}
    expect(set(now) == set(data["latest"]), "the same countries have a recent survey")
    expect(all(data["latest"][c][0] == y and all(abs(a - t[c][y]) < 0.0501 for a, t in zip(data["latest"][c][1:], (low, high, top))) for c, y in now.items()), "latest shares match the raw files")
    expect(all(low[c][y] < 20 < high[c][y] and top[c][y] < high[c][y] for c, y in now.items()), "shares are in a possible order")
    early = {c: min((y for y in top[c] if 1995 <= y <= 2005), key=lambda y: (abs(y - 2000), y), default=None) for c in now}
    pairs = [(top[c][y], top[c][now[c]]) for c, y in early.items() if y]
    worst = max(now, key=lambda c: top[c][now[c]])
    expect(head.pop("highest") == data["countries"][worst]["name"], "the least even country is named correctly")
    ke = now["KEN"]
    headline(head, {
        "countries": len(now), "low": statistics.median(low[c][y] for c, y in now.items()), "top": statistics.median(top[c][y] for c, y in now.items()),
        "triple": sum(top[c][y] > 3 * low[c][y] for c, y in now.items()), "kenya_year": ke, "kenya_low": low["KEN"][ke], "kenya_top": top["KEN"][ke],
        "highest_value": top[worst][now[worst]], "highest_year": now[worst], "tracked": len(pairs), "fell": sum(b < a for a, b in pairs),
    }, dict.fromkeys(("low", "top", "kenya_low", "kenya_top", "highest_value"), 0.5501))
    claims(f"In the typical country, the richest tenth of people get {head['top']}% of all income, while the poorest fifth get {head['low']}%.")
    return finish()


if __name__ == "__main__":
    sys.exit(main())
