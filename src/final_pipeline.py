# final_pipeline.py - THIS WILL WORK
print("=" * 60)
print("🚀 FINAL UNEMPLOYMENT PIPELINE")
print("=" * 60)

print("\n📦 STEP 1: Importing tools")
import pandas as pd
import sqlite3
print("✅ Tools imported")

print("\n📂 STEP 2: Loading CSV file")
df = pd.read_csv("../data/UnemploymentUS.csv")
print(f"✅ Loaded {len(df):,} rows, {len(df.columns)} columns")

print("\n📋 STEP 3: Column names")
for i, col in enumerate(df.columns, 1):
    print(f"   {i:2}. {col}")

print("\n💾 STEP 4: Saving to database")
conn = sqlite3.connect("../database/unemployment.db")
df.to_sql('unemployment', conn, if_exists='replace', index=False)
conn.close()
print("✅ Database: unemployment.db")
print("✅ Table: 'unemployment' created")

print("\n📊 STEP 5: Sample data")
first_row = df.iloc[0]
print(f"   FIPS Code: {first_row['FIPS Code']}")
print(f"   State/Area: {first_row['State/Area']}")
print(f"   Year: {first_row['Year']}")

print("\n" + "=" * 60)
print("🎉 PIPELINE COMPLETE - READY FOR SQL!")
print("=" * 60)