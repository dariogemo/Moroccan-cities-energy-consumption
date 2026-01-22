import sqlite3

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

with sqlite3.connect("./../data/energy.db") as conn:
    cursor = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table';"
    )
    tables = cursor.fetchall()
print(tables)

with sqlite3.connect("./../data/energy.db") as conn:
    df: pd.DataFrame = pd.read_sql("SELECT * FROM marrakech", conn)

df.columns = ["date", "zone1", "zone2"]
df["date"] = pd.to_datetime(df["date"])
df.set_index("date", drop=True, inplace=True)
df.drop("zone2", axis=1, inplace=True)
df = df.sort_index()

rm = df.rolling(12, center=True, min_periods=1).median()
mad = (df - rm).abs().rolling(12, center=True, min_periods=1).median()
df = df.mask((df - rm).abs() > 3 * mad, rm)

n = len(df)
train = df.iloc[:int(0.8*n)]
test  = df.iloc[int(0.8*n):]

with sqlite3.connect("./../data/energy.db") as conn:
    train.to_sql("marrakech_train", conn, if_exists="replace")
    test.to_sql("marrakech_test", conn, if_exists="replace")
