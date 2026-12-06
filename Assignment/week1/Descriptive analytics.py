import pandas as pd
import numpy as np

# -------------------------------------------------
# 1. Load the data
# -------------------------------------------------
df = pd.read_csv("API_SL.EMP.VULN.ZS_DS2_en_csv_v2_64161.csv", skiprows=4)

print("=== BASIC INFO ===")
print(f"Total rows in the file: {len(df)}")
print(f"Total columns: {df.shape[1]}")
print()

# -------------------------------------------------
# 2. How many countries / entities are in the data?
# -------------------------------------------------
print("=== NUMBER OF ENTITIES ===")
print(f"Total unique Country Codes: {df['Country Code'].nunique()}")
print(f"Total unique Country Names: {df['Country Name'].nunique()}")
print()
print("Note: This includes both individual countries and regional aggregates")
print("(e.g. South Asia, World, East Asia & Pacific, etc.)")
print()

# How many have actual data in recent years?
for year in ["2020", "2023", "2025"]:
    count = df[year].notna().sum()
    print(f"Entities with data in {year}: {count}")

print()

# -------------------------------------------------
# 3. What share has the feature we are studying?
#    (Vulnerable employment is already a percentage,
#     so we look at how many have non-missing values)
# -------------------------------------------------
print("=== SHARE WITH DATA (FEATURE COVERAGE) ===")
latest_year = "2025"
has_data = df[latest_year].notna().sum()
total = len(df)
share = (has_data / total) * 100

print(f"In {latest_year}:")
print(f"  Entities with data : {has_data}")
print(f"  Total entities     : {total}")
print(f"  Share with data    : {share:.1f}%")
print()

# -------------------------------------------------
# 4. What is the average value?
# -------------------------------------------------
print("=== AVERAGE VALUE ===")
for year in ["2015", "2020", "2023", "2025"]:
    avg = df[year].mean()
    median = df[year].median()
    print(f"{year}:  Mean = {avg:.2f}%   |   Median = {median:.2f}%")

print()

# -------------------------------------------------
# 5. Which group has the highest or lowest value?
# -------------------------------------------------
print("=== HIGHEST AND LOWEST VALUES (2025) ===")

# Create a clean view for the latest year
latest = df[["Country Name", "Country Code", "2025"]].dropna(subset=["2025"])
latest = latest.sort_values("2025")

print("\nLowest 5 (best – lowest vulnerable employment):")
print(latest.head(5).to_string(index=False))

print("\nHighest 5 (worst – highest vulnerable employment):")
print(latest.tail(5).to_string(index=False))

print()
print("=== Pakistan’s position ===")
pak = latest[latest["Country Code"] == "PAK"]
print(pak.to_string(index=False))
