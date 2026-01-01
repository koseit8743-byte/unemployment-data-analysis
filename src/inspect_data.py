# inspect_data.py
import sqlite3
import pandas as pd

print("🔍 INSPECTING YOUR UNEMPLOYMENT DATA")
print("=" * 60)

conn = sqlite3.connect("../database/unemployment.db")

# 1. Check what tables exist
tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table'", conn)
print(f"📋 Tables in database: {tables['name'].tolist()}")

# 2. See the actual column names and types
df = pd.read_sql_query("SELECT * FROM unemployment LIMIT 0", conn)  # Just get schema
print(f"\n📊 Columns in 'unemployment' table ({len(df.columns)} total):")
for col in df.columns:
    print(f"   • {col}")

# 3. Sample data
sample = pd.read_sql_query("SELECT * FROM unemployment LIMIT 3", conn)
print(f"\n👀 Sample rows:")
print(sample.to_string(index=False))

conn.close()