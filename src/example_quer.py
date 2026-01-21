import sqlite3

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

conn = sqlite3.connect("./../data/energy.db")
df = pd.read_sql("SELECT * FROM energy_consumption", conn)
conn.close()

print(df.head(), "\n")
print(df.shape)
print(df.columns)

for col in df.columns:
    if col == "DateTime":
        continue
    print(np.mean(df[col]))
