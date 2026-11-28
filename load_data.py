import sqlite3

import pandas as pd


customers = pd.read_csv("customers.csv")
transactions = pd.read_csv("transactions.csv")


conn = sqlite3.connect("bank.db")

customers.to_sql("customers", conn, if_exists="replace", index=False)
transactions.to_sql("transactions", conn, if_exists="replace", index=False)


row_count = conn.execute("SELECT COUNT(*) FROM transactions").fetchone()[0]
print(f"transactions table has {row_count} rows")

conn.close()