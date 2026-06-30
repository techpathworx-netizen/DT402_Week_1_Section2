"""London Outreach weather dashboard, Flask backend (completed reference).

End state after Week 5 and Week 6 of DT402.
"""
import logging
import os
import re
import sqlite3
import sys
from pathlib import Path

import httpx
from dotenv import load_dotenv
from flask import Flask, abort, jsonify, render_template, request
from flask_caching import Cache
from flask_wtf.csrf import CSRFProtect

WORKSPACE = Path(__file__).parent
DATABASE = WORKSPACE / "instance" / "dashboard.db"

if not DATABASE.exists():
    print(
        "ERROR: instance/dashboard.db not found. "
        "Run `python load_data.py` first.",
        file=sys.stderr,
    )
    sys.exit(1)


# Logging (Week 5 Section 4)
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)


# Environment variables (Week 5 Section 2)
load_dotenv()


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET", "dev-only-not-for-production"
)


# Caching (Week 6 Section 1)
app.config["CACHE_TYPE"] = "SimpleCache"
cache = Cache(app)


# CSRF protection (Week 6 Section 3)
csrf = CSRFProtect(app)


# A simple regex for the filter form's month input.
_MONTH_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


def query_db(sql: str, args: tuple = ()) -> list[dict]:
    """Run a parameterised query and return rows as dicts."""
    with sqlite3.connect(DATABASE) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(r) for r in conn.execute(sql, args).fetchall()]


@app.get("/")
def index():
    return render_template("dashboard.html", selected_month=None)


@app.get("/api/temperatures")
@cache.cached(timeout=300)
def temperatures():
    # Anchor "last 90 days" to the latest date in the data, not to today's
    # wall-clock date (the dataset stops on 2026-01-01).
    rows = query_db(
        "SELECT date, mean_temp FROM daily_summary "
        "WHERE date >= date((SELECT MAX(date) FROM daily_summary), '-90 days') "
        "ORDER BY date"
    )
    app.logger.info("served temperatures: %d rows", len(rows))
    return jsonify(rows)


@app.get("/api/cold_days_by_month")
def cold_days_by_month():
    rows = query_db(
        "SELECT CAST(strftime('%Y', date) AS INTEGER) AS year, "
        "       CAST(strftime('%m', date) AS INTEGER) AS month, "
        "       SUM(is_cold_day) AS cold_days "
        "FROM daily_summary GROUP BY year, month ORDER BY year, month"
    )
    app.logger.info("served cold_days_by_month: %d rows", len(rows))
    return jsonify(rows)


@app.get("/api/temperature_rolling_7d")
def temperature_rolling_7d():
    """7-day rolling mean of daily mean temperature, last 90 days.

    Pure-SQL workload, kept synchronous. The async view in this app is
    /api/forecast, where the third-party HTTP call genuinely benefits.
    """
    rows = query_db(
        "WITH d AS (SELECT date, mean_temp FROM daily_summary ORDER BY date) "
        "SELECT date, "
        "       AVG(mean_temp) OVER ("
        "         ORDER BY date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW"
        "       ) AS rolling_mean "
        "FROM d "
        "WHERE date >= date((SELECT MAX(date) FROM daily_summary), '-90 days')"
    )
    app.logger.info("served temperature_rolling_7d: %d rows", len(rows))
    return jsonify(rows)


@app.get("/api/forecast")
@cache.cached(timeout=3600)
async def forecast():
    """Seven-day forecast for central London from Open-Meteo.

    Async because the third-party HTTP call is where the worker would
    otherwise block. The cache wraps the whole view, so on a cache hit
    no HTTP call is made.
    """
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            r = await client.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": 51.49,
                    "longitude": -0.16,
                    "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
                    "timezone": "Europe/London",
                },
            )
        r.raise_for_status()
        data = r.json()
    except httpx.HTTPError as exc:
        app.logger.warning("forecast API failed: %s", exc)
        abort(502, description="forecast service unavailable")

    if "daily" not in data:
        app.logger.warning("forecast API returned unexpected shape")
        abort(502, description="forecast service returned unexpected data")

    daily = data["daily"]
    rows = [
        {"date": d, "max_temp": tmax, "min_temp": tmin, "rain_mm": pr}
        for d, tmax, tmin, pr in zip(
            daily["time"],
            daily["temperature_2m_max"],
            daily["temperature_2m_min"],
            daily["precipitation_sum"],
        )
    ]
    app.logger.info("served forecast: %d days", len(rows))
    return jsonify(rows)


@app.post("/filter")
def apply_filter():
    """Re-render the dashboard for a specific YYYY-MM month."""
    raw = request.form.get("month", "")
    if not _MONTH_RE.match(raw):
        abort(400, description="month must be YYYY-MM")
    return render_template("dashboard.html", selected_month=raw)


@app.errorhandler(404)
def not_found(_):
    return jsonify(error="not found"), 404


@app.errorhandler(500)
def server_error(error):
    app.logger.error("500: %s", error)
    return jsonify(error="server error"), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000, host="0.0.0.0")
