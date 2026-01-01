# analyze_data.py
import sqlite3
import pandas as pd

print("📊 UNEMPLOYMENT DATA ANALYSIS")
print("=" * 60)

conn = sqlite3.connect("../database/unemployment.db")

print("1️⃣ BASIC STATISTICS:")
query1 = """
SELECT 
    COUNT(*) as total_records,
    MIN(year) as earliest_year,
    MAX(year) as latest_year,
    COUNT(DISTINCT state) as unique_states
FROM unemployment_clean
"""
result1 = pd.read_sql_query(query1, conn)
print(result1.to_string(index=False))

print("\n2️⃣ HIGHEST UNEMPLOYMENT RATES (Top 5):")
query2 = """
SELECT 
    state,
    year,
    ROUND(unemployment_rate * 100, 1) as unemployment_pct,
    total_unemployment
FROM unemployment_clean
ORDER BY unemployment_rate DESC
LIMIT 5
"""
result2 = pd.read_sql_query(query2, conn)
print(result2.to_string(index=False))

print("\n3️⃣ NATIONAL AVERAGE BY YEAR:")
query3 = """
SELECT 
    year,
    ROUND(AVG(unemployment_rate) * 100, 2) as avg_unemployment_pct,
    SUM(total_unemployment) as total_unemployed
FROM unemployment_clean
GROUP BY year
ORDER BY year DESC
LIMIT 10
"""
result3 = pd.read_sql_query(query3, conn)
print(result3.to_string(index=False))

print("\n4️⃣ STATES WITH WORST UNEMPLOYMENT IN 2020:")
query4 = """
SELECT 
    state,
    ROUND(unemployment_rate * 100, 1) as unemployment_pct,
    total_unemployment
FROM unemployment_clean
WHERE year = 2020
ORDER BY unemployment_rate DESC
LIMIT 10
"""
result4 = pd.read_sql_query(query4, conn)
print(result4.to_string(index=False))

conn.close()

print("\n" + "=" * 60)
print("🎉 ANALYSIS COMPLETE!")
print("=" * 60)