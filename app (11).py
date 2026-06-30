"""Unit test for the `query_db` helper."""
import sqlite3

import app as app_module


def test_query_db_returns_list_of_dicts(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"
    with sqlite3.connect(db_path) as conn:
        conn.execute("CREATE TABLE t (name TEXT, n INTEGER)")
        conn.execute("INSERT INTO t VALUES (?, ?)", ("Mon", 5))

    monkeypatch.setattr(app_module, "DATABASE", db_path)

    rows = app_module.query_db("SELECT name, n FROM t WHERE n > ?", (4,))

    assert rows == [{"name": "Mon", "n": 5}]
