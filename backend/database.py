import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "subtrack.db"


def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS subscriptions (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price INTEGER NOT NULL CHECK (price > 0),
                interval TEXT NOT NULL CHECK (interval IN ('monthly', 'yearly')),
                next_payment TEXT NOT NULL
            )
        """)
        conn.commit()


def get_subscriptions() -> list[dict]:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM subscriptions ORDER BY name").fetchall()

        return [dict(row) for row in rows]


def get_subscription(subscription_id: int) -> dict | None:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute(
            "SELECT * FROM subscriptions WHERE id = ?",
            (subscription_id,),
        ).fetchone()

        return dict(row) if row else None


def create_subscription(
    name: str,
    category: str,
    price: int,
    interval: str,
    next_payment: str,
) -> int | None:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cursor = conn.execute(
            """
            INSERT INTO subscriptions
            (name, category, price, interval, next_payment)
            VALUES (?, ?, ?, ?, ?)
            """,
            (name, category, price, interval, next_payment),
        )
        conn.commit()

        return cursor.lastrowid


def update_subscription(
    subscription_id: int,
    name: str,
    category: str,
    price: int,
    interval: str,
    next_payment: str,
) -> bool:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cursor = conn.execute(
            """
            UPDATE subscriptions
            SET name = ?, category = ?, price = ?,
                interval = ?, next_payment = ?
            WHERE id = ?
            """,
            (
                name,
                category,
                price,
                interval,
                next_payment,
                subscription_id,
            ),
        )
        conn.commit()

        return cursor.rowcount > 0


def delete_subscription(subscription_id: int) -> bool:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cursor = conn.execute(
            "DELETE FROM subscriptions WHERE id = ?",
            (subscription_id,),
        )
        conn.commit()

        return cursor.rowcount > 0
