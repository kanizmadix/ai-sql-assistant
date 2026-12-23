"""Regression tests for sales fan-out when joining product reviews."""

import sqlite3
from contextlib import closing
from pathlib import Path

import db
from query_validator import validate_sql

ROOT = Path(__file__).resolve().parents[1]
REPORT = (ROOT / "examples/sales_by_product.sql").read_text()


def test_equal_amounts_and_products_without_reviews(tmp_path, monkeypatch):
    path = tmp_path / "store.db"
    monkeypatch.setattr(db, "DB_PATH", str(path))
    with closing(sqlite3.connect(path)) as conn:
        conn.executescript("""
            CREATE TABLE products(id INTEGER PRIMARY KEY, name TEXT);
            CREATE TABLE orders(product_id INTEGER, total REAL, status TEXT);
            CREATE TABLE reviews(product_id INTEGER, rating INTEGER);
            INSERT INTO products VALUES (1, 'Lamp'), (2, 'Lamp'), (3, 'Desk');
            INSERT INTO orders VALUES (1, 20, 'completed'), (1, 20, 'completed'),
                (2, 40, 'completed'), (3, 15, 'cancelled'), (1, 70, 'pending');
            INSERT INTO reviews VALUES (1, 5), (1, 4), (3, 2);
        """)
    assert validate_sql(REPORT).ok
    result = db.execute_query(REPORT)
    assert result["error"] is None
    assert result["results"] == [
        [1, "Lamp", 2, 40, 2, 4.5],
        [2, "Lamp", 1, 40, 0, None],
    ]


def test_bundled_report_reconciles_by_product():
    with closing(sqlite3.connect(f"file:{ROOT / 'ecommerce.db'}?mode=ro", uri=True)) as conn:
        rows = conn.execute(REPORT).fetchall()
        expected = conn.execute("""
            SELECT product_id, COUNT(*), ROUND(SUM(total), 2)
            FROM orders WHERE status = 'completed' GROUP BY product_id ORDER BY product_id
        """).fetchall()
        assert expected
        assert sorted((r[0], r[2], r[3]) for r in rows) == expected
