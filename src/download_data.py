"""Refresh the World Bank files this project uses. Newer files will change the results."""
import datetime

import worldbank as wb

SERIES = ["SI.DST.FRST.20", "SI.DST.05TH.20", "SI.DST.10TH.10"]


def main():
    """Download every raw file and record where it came from."""
    wb.RAW.mkdir(parents=True, exist_ok=True)
    for code in SERIES:
        (wb.RAW / f"{code}.zip").write_bytes(wb.fetch(code))
        print("downloaded", code)
    today = datetime.date.today().isoformat()
    wb.write_json(wb.ROOT / "data" / "sources.json", [wb.describe(code, today) for code in SERIES])


if __name__ == "__main__":
    main()
