"""Build one SQLite database per coin from the CSVs in this folder.

Run from the repository root:  python data/build_databases.py
"""
import sqlite3
import pandas as pd
import glob
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# get al csvs the 4 and read them
for csv_path in glob.glob(os.path.join(HERE, "coin_*.csv")):
    # Derive the coin name from the filename, e.g. "coin_Bitcoin.csv" → "Bitcoin"
    fname = os.path.basename(csv_path)
    coin = fname.replace("coin_", "").replace(".csv", "")

    df = pd.read_csv(csv_path)
    # Optional: Parse the Date column as datetime
    df["Date"] = pd.to_datetime(df["Date"])

# create database for each
    db_name = os.path.join(HERE, f"{coin.lower()}.db")
    conn = sqlite3.connect(db_name)

# 4. Write the DataFrame into a table e.g. BITCOIN, hard code it so it knows table nmaes
    table_name = coin.upper()
    df.to_sql(table_name, conn, if_exists="replace", index=False)

    conn.close()
    print(f"Created {db_name} with table {table_name} ({len(df)} rows).")
