import sqlite3
from pathlib import Path

import pandas as pd


def create_database(conn: sqlite3.Connection, city: str):
    """
    Load CSV into SQLite database.
    """
    print(f"Creating sqlite table for {city.upper()}")

    data_path = Path(__file__).parent.parent / "data"
    xlsx_path = data_path / f"raw_{city}.xlsx"
    if not xlsx_path.exists():
        print(f"Warning: {xlsx_path} not found. Skipping {city}.")
        return

    df = pd.read_excel(xlsx_path)

    df.to_sql(city, conn, if_exists="replace", index=False)

    # Optional check
    print(pd.read_sql(f"SELECT * FROM {city} LIMIT 2", conn))

    print(f"Table for {city.upper()} created in database\n")

if __name__ == "__main__":
    cities: list[str] = ["boujdor", "foumeloued", "laayoune", "marrakech"]
    with sqlite3.connect("./../data/energy.db") as conn:
        for city in cities:
            create_database(conn, city)
