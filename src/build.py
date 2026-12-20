"""Turn the raw World Bank files into the results tables and the dashboard data.

Run from anywhere:  python src/build.py
"""
import pandas as pd

import worldbank as wb

CODES = {"low": "SI.DST.FRST.20", "high": "SI.DST.05TH.20", "top": "SI.DST.10TH.10"}
SINCE = 2015


def latest(data, people):
    """Each country's latest survey since 2015, with the three shares from the same year."""
    rows = []
    for code in people.index.intersection(data["top"].index):
        line = data["top"].loc[code, SINCE:].dropna()
        if len(line):
            year = line.index[-1]
            rows.append((code, people.loc[code, "name"], int(year), *(round(float(data[k].loc[code, year]), 1) for k in CODES)))
    return pd.DataFrame(rows, columns=["code", "country", "year", *CODES])


def change(data, now):
    """Richest tenth's share in the survey nearest to 2000 and in the latest survey."""
    rows = []
    for row in now.itertuples():
        early = data["top"].loc[row.code, 1995:2005].dropna()
        if len(early):
            year = min(early.index, key=lambda y: (abs(y - 2000), y))
            rows.append((row.code, row.country, int(year), float(early[year]), row.year, row.top))
    return pd.DataFrame(rows, columns=["code", "country", "then_year", "then", "now_year", "now"])


def main():
    """Build everything."""
    data = {key: wb.load(code) for key, code in CODES.items()}
    people = wb.countries(CODES["top"])
    now = latest(data, people)
    moved = change(data, now)
    kenya, highest = now.set_index("code").loc["KEN"], now.sort_values("top").iloc[-1]
    head = {
        "countries": len(now), "low": round(float(now["low"].median())), "top": round(float(now["top"].median())), "triple": int((now["top"] > 3 * now["low"]).sum()),
        "kenya_year": int(kenya["year"]), "kenya_low": round(kenya["low"]), "kenya_top": round(kenya["top"]),
        "highest": highest["country"], "highest_value": round(highest["top"]), "highest_year": int(highest["year"]),
        "tracked": len(moved), "fell": int((moved["now"] < moved["then"]).sum()),
    }
    wb.write_table("latest_shares", now)
    wb.write_table("change_since_2000", moved.round(1))
    wb.publish(10, head, {"low": data["low"], "top": data["top"]}, people, latest={r.code: [r.year, r.low, r.high, r.top] for r in now.itertuples()})
    return now, moved


if __name__ == "__main__":
    main()
