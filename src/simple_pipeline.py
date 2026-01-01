# simple_pipeline.py - FIXED VERSION
print("=" * 50)
print("MY FIRST DATA PIPELINE")
print("=" * 50)

# LINE 1-3: Get tools ready
print("\nSTEP 1: Getting tools ready...")
import pandas as pd  # Get the pandas toolbox
import sqlite3       # Get the SQLite toolbox
print("✅ Got pandas and sqlite3")

# LINE 4-5: DEFINE df HERE (Create the box)
print("\nSTEP 2: Loading your unemployment data...")
try:
    # THIS LINE DEFINES df (creates the box with data inside)
    df = pd.read_csv("../data/UnemploymentUS.csv")  # ⭐⭐⭐ DEFINING df HERE ⭐⭐⭐
    
    # NOW df EXISTS! We can use it:
    print(f"✅ SUCCESS! Loaded the file")
    print(f"   📊 Rows: {len(df):,}")      # ✅ OK: df is defined now
    print(f"   📋 Columns: {len(df.columns)}")  # ✅ OK: df is defined now
    
    # Show what columns we have
    print(f"   📝 Column names:")
    for i, col in enumerate(df.columns[:5], 1):  # First 5 columns only
        print(f"      {i}. {col}")
        
except Exception as e:
    print(f"❌ ERROR: {e}")
    print("\n💡 The error happened WHEN TRYING TO CREATE df")
    print("   Common reasons:")
    print("   1. File not found at ../data/UnemploymentUS.csv")
    print("   2. File is corrupted or wrong format")
    print("   3. Need different encoding: pd.read_csv(..., encoding='latin1')")
    exit()  # Stop here if error

# LINE 6: Save to database (df is DEFINED, so we can use it)
print("\nSTEP 3: Saving to database...")
try:
    conn = sqlite3.connect("../database/unemployment.db")
    df.to_sql('my_unemployment_data', conn, if_exists='replace', index=False)  # ✅ df exists here
    conn.close()
    print("✅ Data saved to database!")
    print("   📁 File: ../database/unemployment.db")
    print("   📊 Table: my_unemployment_data")
except Exception as e:
    print(f"❌ Database error: {e}")

print("\n" + "=" * 50)
print("🎉 PIPELINE COMPLETED!")
print("=" * 50)