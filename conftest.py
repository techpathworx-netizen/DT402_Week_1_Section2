"""Load `data/open-meteo-london.csv` into `instance/dashboard.db`.

This script is already complete. Run it once after the Codespace finishes
building (the post-create hook does this automatically for you).

Re-run it any time you refresh the CSV.

Usage:
    python load_data.py
"""
import sqlite3
import sys
from pathlib import Path

import pandas as pd

WORKSPACE = Path(__file__).parent
DATA_CSV = WORKSPACE / "data" / "open-meteo-london.csv"
DATABASE = WORKSPACE / "instance" / "dashboard.db"


def main() -> int:
    if not DATA_CSV.exists():
        print(f"ERROR: dataset not found at {DATA_CSV}", file=sys.stderr)
        return 1

    DATABASE.parent.mkdir(exist_ok=True)

    print(f"Reading {DATA_CSV} ...")
    hourly = pd.read_csv(
        DATA_CSV,
        skiprows=3,
        nrows=26_328,
        parse_dates=["time"],
        low_memory=False,
    )
    hourly.columns = [c.split(" (")[0] for c in hourly.columns]
    print(f"  loaded {len(hourly):,} hourly rows")

    daily = (
        hourly.set_index("time")
        .resample("D")
        .agg(
            min_temp=("temperature_2m", "min"),
            max_temp=("temperature_2m", "max"),
            mean_temp=("temperature_2m", "mean"),
            total_rain=("rain", "sum"),
        )
        .reset_index()
        .rename(columns={"time": "date"})
    )
    daily["date"] = daily["date"].dt.strftime("%Y-%m-%d")
    daily["is_cold_day"] = (daily["min_temp"] <= 2).astype(int)
    daily["is_cold_and_wet"] = (
        daily["is_cold_day"] & (daily["total_rain"] >= 1)
    ).astype(int)
    print(f"  aggregated to {len(daily):,} daily rows")

    with sqlite3.connect(DATABASE) as conn:
        daily.to_sql("daily_summary", conn, if_exists="replace", index=False)
    print(f"Wrote daily_summary to {DATABASE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
