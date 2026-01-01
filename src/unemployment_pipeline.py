print("🚀 STARTING UNEMPLOYMENT DATA PIPELINE")
print("=" * 60)

print("\n[1/4] Loading tools...")
import pandas as pd
import sqlite3
print("✅ Pandas & SQLite loaded")

print("\n[2/4] Loading CSV file...")
df = pd.read_csv("../data/UnemploymentUS.csv")
print(f"✅ Loaded {len(df):,} rows, {len(df.columns)} columns")
print(f"   Columns: {list(df.columns)[:3]}...")  # Show first 3

print("\n[3/4] Connecting to database...")
conn = sqlite3.connect("../database/unemployment.db")
print("✅ Database connected")

print("\n[4/4] Saving data to table...")
df.to_sql('unemployment_data', conn, if_exists='replace', index=False)
conn.close()
print("✅ Data saved to 'unemployment_data' table")

print("\n" + "=" * 60)
print("🎉 PIPELINE COMPLETE!")
print("=" * 60)
print(f"\n📊 Dataset: {len(df):,} unemployment records")
print(f"📁 Database: unemployment.db")
print(f"📋 Table: unemployment_data")