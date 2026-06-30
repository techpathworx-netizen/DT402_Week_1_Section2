"""London Outreach weather dashboard, Flask backend.

Develop this app section by section as the Week 5 and Week 6 tutorials
guide you. Each ``TODO`` marker is tagged with the week and section that
asks you to complete it. Do not delete the markers until the code that
replaces them is in place.

Open this file in your Codespace and use the **Todo Tree** extension in the
bottom-left activity bar to jump between markers.
"""
import sqlite3
import sys
from pathlib import Path

from flask import Flask, jsonify, render_template

# TODO Week 5 Section 4:
#   1. Import the standard-library ``logging`` module.
#   2. Below this comment, call ``logging.basicConfig`` once at module load,
#      writing to ``app.log`` at INFO level. The eLearning Week 5 §4 tutorial
#      shows the exact format string to use.

# TODO Week 5 Section 2:
#   Import ``load_dotenv`` from ``dotenv`` and ``os`` so you can read
#   ``FLASK_SECRET`` from the environment further down.

# TODO Week 6 Section 1:
#   Import ``Cache`` from ``flask_caching``.

# TODO Week 6 Section 2:
#   Import ``httpx`` and ``request`` and ``abort`` from ``flask`` (you will
#   need ``abort`` to return 502 when the forecast API is unavailable).

# TODO Week 6 Section 3:
#   Import ``CSRFProtect`` from ``flask_wtf.csrf`` and ``request`` from
#   ``flask`` (if you have not already imported it in Section 2).


WORKSPACE = Path(__file__).parent
DATABASE = WORKSPACE / "instance" / "dashboard.db"

if not DATABASE.exists():
    print(
        "ERROR: instance/dashboard.db not found. "
        "Run `python load_data.py` first.",
        file=sys.stderr,
    )
    sys.exit(1)


app = Flask(__name__)

# TODO Week 5 Section 2:
#   Below this comment:
#     1. Call ``load_dotenv()`` to read the project's ``.env`` file.
#     2. Set ``app.config["SECRET_KEY"] = os.environ["FLASK_SECRET"]``.
#        If ``FLASK_SECRET`` is missing this raises ``KeyError`` at startup,
#        which is the right behaviour: refuse to start without a secret.

# TODO Week 6 Section 1:
#   Configure a SimpleCache backend:
#       app.config["CACHE_TYPE"] = "SimpleCache"
#       cache = Cache(app)

# TODO Week 6 Section 3:
#   Enable CSRF protection:
#       csrf = CSRFProtect(app)


def query_db(sql: str, args: tuple = ()) -> list[dict]:
    """Run a parameterised query and return rows as dicts.

    Always pass user-controlled values via the ``args`` tuple. Never build
    the SQL string with f-strings or concatenation. See Week 4 Section 1
    for why this matters.
    """
    # TODO Week 5 Section 2:
    #   Replace the NotImplementedError with the real body:
    #     - open a sqlite3 connection to DATABASE in a ``with`` block
    #     - set conn.row_factory = sqlite3.Row
    #     - run conn.execute(sql, args).fetchall()
    #     - return a list of plain dicts (one per row)
    raise NotImplementedError(
        "query_db is incomplete. Complete it in Week 5 Section 2 "
        "of the eLearning materials."
    )


@app.get("/")
def index():
    # TODO Week 5 Section 1:
    #   Replace the return string with a small HTML welcome page that
    #   includes today's date (use ``datetime.date.today().isoformat()``).
    #
    # TODO Week 5 Section 3:
    #   Replace the welcome string with
    #       return render_template("dashboard.html")
    #   You will also need to pass ``selected_month=None`` once Week 6 §3
    #   introduces the filter form.
    return (
        "<h1>Welcome route not yet implemented</h1>"
        "<p>Complete Week 5 Section 1 of the DT402 eLearning materials.</p>"
    )


# TODO Week 5 Section 2:
#   Add the /api/temperatures endpoint.
#   It should query daily_summary for the last 90 days of (date, mean_temp)
#   and return jsonify(rows). The Week 5 §2 tutorial gives the exact SQL.


# TODO Week 5 Section 2:
#   Add the /api/cold_days_by_month endpoint.
#   It should group by year and month, sum is_cold_day, and return
#   jsonify(rows). The Week 5 §2 tutorial gives the SQL using strftime.


# TODO Week 6 Section 1:
#   1. Decorate /api/temperatures (above) with @cache.cached(timeout=300).
#   2. Add a new endpoint /api/temperature_rolling_7d.
#      This is a regular ``def`` view (pure SQL workload, no remote I/O).
#      Use a SQL window function to compute a seven-day rolling mean of
#      mean_temp over the last 90 days. The Week 6 §1 tutorial gives the SQL.


# TODO Week 6 Section 2:
#   Add the /api/forecast endpoint.
#   1. Decorate it with @cache.cached(timeout=3600).
#   2. Make it ``async def``; this is where async pays off because the
#      view waits on a third-party HTTP call.
#   3. Use ``async with httpx.AsyncClient(timeout=5.0) as client`` and
#      ``await client.get(...)`` to call the Open-Meteo forecast API.
#   4. Use r.raise_for_status() and validate the response shape.
#   5. On HTTP failure, log a warning and abort(502).
#   6. Return jsonify(rows) shaped as [{date, max_temp, min_temp, rain_mm}, ...].


# TODO Week 6 Section 3:
#   Add the /filter route (POST) that:
#   1. Accepts a "month" form value validated against ^\d{4}-(0[1-9]|1[0-2])$
#   2. Calls render_template("dashboard.html", selected_month=raw)
#   3. abort(400) if the month is malformed.


# TODO Week 5 Section 4:
#   Add an @app.errorhandler(404) that returns jsonify(error="not found"), 404


# TODO Week 5 Section 4:
#   Add an @app.errorhandler(500) that:
#   1. Calls app.logger.error to record the exception.
#   2. Returns jsonify(error="server error"), 500


if __name__ == "__main__":
    # In Codespaces, host="0.0.0.0" is required for the forwarded port to work.
    app.run(debug=True, port=5000, host="0.0.0.0")
