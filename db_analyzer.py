import sqlite3
import time
from pathlib import Path

import pandas as pd


DB_PATH = Path(__file__).parent / "analytics.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    """Create a sample database for demonstration."""

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                city TEXT,
                signup_date TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY,
                customer_id INTEGER,
                amount REAL,
                order_date TEXT,
                status TEXT,
                FOREIGN KEY(customer_id)
                REFERENCES customers(customer_id)
            )
        """)

        customer_count = conn.execute(
            "SELECT COUNT(*) FROM customers"
        ).fetchone()[0]

        if customer_count == 0:
            customers = [
                (1, "Aarav", "Delhi", "2026-01-10"),
                (2, "Riya", "Mumbai", "2026-01-12"),
                (3, "Kabir", "Pune", "2026-01-15"),
                (4, "Ananya", "Jaipur", "2026-01-20"),
                (5, "Vivaan", "Indore", "2026-02-01"),
            ]

            conn.executemany("""
                INSERT INTO customers
                VALUES (?, ?, ?, ?)
            """, customers)

            orders = [
                (1, 1, 1200, "2026-02-02", "Completed"),
                (2, 2, 2500, "2026-02-03", "Completed"),
                (3, 1, 800, "2026-02-04", "Pending"),
                (4, 3, 3100, "2026-02-05", "Completed"),
                (5, 4, 1500, "2026-02-06", "Cancelled"),
                (6, 5, 4200, "2026-02-07", "Completed"),
            ]

            conn.executemany("""
                INSERT INTO orders
                VALUES (?, ?, ?, ?, ?)
            """, orders)


def get_tables():

    with get_connection() as conn:
        rows = conn.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
            ORDER BY name
        """).fetchall()

    return [row[0] for row in rows]


def get_table_details(table_name):

    if table_name not in get_tables():
        raise ValueError("Unknown table.")

    with get_connection() as conn:

        columns = conn.execute(
            f'PRAGMA table_info("{table_name}")'
        ).fetchall()

        count = conn.execute(
            f'SELECT COUNT(*) FROM "{table_name}"'
        ).fetchone()[0]

    return {
        "columns": columns,
        "rows": count
    }


def execute_read_query(query):

    query = query.strip()

    if not query:
        raise ValueError("Enter a SQL query.")

    # Allow one statement only.
    if ";" in query.rstrip(";"):
        raise ValueError("Only one SQL statement is allowed.")

    if not (
        query.upper().startswith("SELECT ")
        or query.upper().startswith("WITH ")
    ):
        raise ValueError("Only SELECT and WITH queries are allowed.")

    connection = sqlite3.connect(
        f"file:{DB_PATH.as_posix()}?mode=ro",
        uri=True
    )

    # SQLite authorizer blocks write operations and
    # schema changes, including inside a WITH query.
    denied_actions = {
        sqlite3.SQLITE_INSERT,
        sqlite3.SQLITE_UPDATE,
        sqlite3.SQLITE_DELETE,
        sqlite3.SQLITE_CREATE_INDEX,
        sqlite3.SQLITE_CREATE_TABLE,
        sqlite3.SQLITE_CREATE_TEMP_INDEX,
        sqlite3.SQLITE_CREATE_TEMP_TABLE,
        sqlite3.SQLITE_CREATE_TEMP_TRIGGER,
        sqlite3.SQLITE_CREATE_TEMP_VIEW,
        sqlite3.SQLITE_CREATE_TRIGGER,
        sqlite3.SQLITE_CREATE_VIEW,
        sqlite3.SQLITE_DROP_INDEX,
        sqlite3.SQLITE_DROP_TABLE,
        sqlite3.SQLITE_DROP_TEMP_INDEX,
        sqlite3.SQLITE_DROP_TEMP_TABLE,
        sqlite3.SQLITE_DROP_TEMP_TRIGGER,
        sqlite3.SQLITE_DROP_TEMP_VIEW,
        sqlite3.SQLITE_DROP_TRIGGER,
        sqlite3.SQLITE_DROP_VIEW,
        sqlite3.SQLITE_ALTER_TABLE,
        sqlite3.SQLITE_ATTACH,
        sqlite3.SQLITE_DETACH,
        sqlite3.SQLITE_PRAGMA,
        sqlite3.SQLITE_TRANSACTION,
        sqlite3.SQLITE_SAVEPOINT,
        sqlite3.SQLITE_REINDEX,
        sqlite3.SQLITE_ANALYZE,
    }

    def authorize(action, arg1, arg2, database, trigger):
        if action in denied_actions:
            return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK

    connection.set_authorizer(authorize)

    start = time.perf_counter()

    try:
        cursor = connection.execute(query)

        rows = cursor.fetchall()

        elapsed = (time.perf_counter() - start) * 1000

        df = pd.DataFrame(
            rows,
            columns=[
                description[0]
                for description in cursor.description
            ]
        )

        return df, round(elapsed, 3)

    finally:
        connection.close()


def get_database_size():

    if not DB_PATH.exists():
        return 0

    return round(
        DB_PATH.stat().st_size / 1024,
        2
    )