# clean_data.py
import pandas as pd
import sqlite3

print("🧹 UNEMPLOYMENT DATA CLEANING")
print("=" * 60)

# 1. Load from database
conn = sqlite3.connect("../database/unemployment.db")
df = pd.read_sql_query("SELECT * FROM unemployment", conn)
conn.close()

print(f"📥 Loaded {len(df):,} rows, {len(df.columns)} columns")
print(f"   First 3 original columns: {list(df.columns)[:3]}")

# 2. CLEAN COLUMN NAMES (Most Important Step!)
print("\n🔄 STEP 1: Cleaning column names...")

# Define new column names
column_mapping = {
    'FIPS Code': 'fips_code',
    'State/Area': 'state',
    'Year': 'year',
    'Month': 'month',
    'Total Civilian Non-Institutional Population in State/Area': 'total_population',
    'Total Civilian Labor Force in State/Area': 'labor_force',
    'Percent (%) of State/Area\'s Population': 'population_percent',
    'Total Employment in State/Area': 'total_employment',
    'Percent (%) of Labor Force Employed in State/Area': 'employment_percent',
    'Total Unemployment in State/Area': 'total_unemployment',
    'Percent (%) of Labor Force Unemployed in State/Area': 'unemployment_rate'
}

# Rename columns
df = df.rename(columns=column_mapping)

print("✅ Column names cleaned:")
for old, new in list(column_mapping.items())[:4]:  # Show first 4 changes
    print(f"   {old[:30]}... → {new}")

# 3. CLEAN DATA VALUES
print("\n🔄 STEP 2: Cleaning data values...")

# Fix numbers with commas (2,605,000 → 2605000)
numeric_columns = ['total_population', 'labor_force', 'total_employment', 'total_unemployment']
for col in numeric_columns:
    if col in df.columns:
        # Remove commas and convert to numbers
        df[col] = df[col].astype(str).str.replace(',', '').astype(float)
        print(f"   Cleaned {col}: removed commas")

# Convert percent columns to decimals (57.0 → 0.57)
percent_columns = ['population_percent', 'employment_percent', 'unemployment_rate']
for col in percent_columns:
    if col in df.columns:
        df[col] = df[col] / 100
        print(f"   Converted {col}: to decimal (÷ 100)")

# 4. CHECK FOR MISSING VALUES
print("\n🔍 STEP 3: Checking data quality...")
missing = df.isnull().sum()
if missing.sum() > 0:
    print(f"   Found {missing.sum():,} missing values")
    for col, count in missing[missing > 0].items():
        print(f"     • {col}: {count:,} missing")
else:
    print("   ✅ No missing values found")

# 5. SAVE CLEANED DATA
print("\n💾 STEP 4: Saving cleaned data...")
conn = sqlite3.connect("../database/unemployment.db")
df.to_sql('unemployment_clean', conn, if_exists='replace', index=False)
conn.close()

print("✅ Cleaned data saved as 'unemployment_clean' table")

# 6. SHOW RESULTS
print("\n📊 FINAL CLEANED DATA STRUCTURE:")
print(f"   Rows: {df.shape[0]:,}, Columns: {df.shape[1]}")
print(f"   Clean columns: {list(df.columns)}")

print(f"\n👀 Sample of cleaned data:")
sample = df.head(3)
for col in ['state', 'year', 'total_population', 'unemployment_rate']:
    print(f"   {col}: {sample[col].iloc[0]}")

print("\n" + "=" * 60)
print("🎉 DATA CLEANING COMPLETE!")
print("=" * 60)
print("\n✅ Ready for SQL analysis with clean column names!")
print("   Use: SELECT state, year, unemployment_rate FROM unemployment_clean")