"""Connect to the project database and initialize the data table when absent."""
import sqlite3
from pathlib import Path

import pandas as pd

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"
CSV_PATH = DB_PATH.parent / "raw.csv"


def connect_database(path=DB_PATH):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)

    if path == DB_PATH and CSV_PATH.exists():
        exists = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='records'"
        ).fetchone()

        if not exists:
            pd.read_csv(CSV_PATH).to_sql(
                "records", conn, if_exists="fail", index=False
            )

    return conn

