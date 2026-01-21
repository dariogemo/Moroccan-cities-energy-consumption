import sqlite3

import pandas as pd

conn = sqlite3.connect("./../data/energy.db")
QUERY: str = "SELECT * FROM energy_consumption"
df: pd.DataFrame = pd.read_sql(QUERY, conn)

df.columns = ["Datetime",
              ""]
