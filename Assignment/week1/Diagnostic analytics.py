import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------------------------
# Load the data
# -------------------------------------------------
df = pd.read_csv("API_SL.EMP.VULN.ZS_DS2_en_csv_v2_64161.csv", skiprows=4)

# -------------------------------------------------
# 1. Is the result different for countries?
#    (Compare Pakistan with key groups)
# -------------------------------------------------
print("=== 1. DIFFERENCES BETWEEN COUNTRIES / REGIONS ===")

# Select key entities
focus_codes = ["PAK", "IND", "BGD", "AFG", "SAS", "WLD", "EAS", "CHN"]
focus = df[df["Country Code"].isin(focus_codes)].copy()

# Latest year comparison
latest_year = "2025"
comparison = focus[["Country Name", "Country Code", latest_year]].dropna()
comparison = comparison.sort_values(latest_year)

print(f"\nVulnerable employment in {latest_year}:")
print(comparison.to_string(index=False))

print("\nKey gaps in 2025:")
pak_val = comparison.loc[comparison["Country Code"] == "PAK", latest_year].values[0]
world_val = comparison.loc[comparison["Country Code"] == "WLD", latest_year].values[0]
sas_val = comparison.loc[comparison["Country Code"] == "SAS", latest_year].values[0]

print(f"Pakistan vs World        : {pak_val - world_val:+.1f} percentage points")
print(f"Pakistan vs South Asia   : {pak_val - sas_val:+.1f} percentage points")

# -------------------------------------------------
# 2. How does it vary over time?
# -------------------------------------------------
print("\n\n=== 2. VARIATION OVER TIME ===")

years = [str(y) for y in range(1991, 2026)]

# Create a clean long-format table for selected countries
time_data = focus.set_index("Country Name")[years].T
time_data.index.name = "Year"
time_data = time_data.reset_index()

print("\nSelected years overview:")
selected_years = ["1991", "2000", "2010", "2015", "2020", "2023", "2025"]
print(time_data[time_data["Year"].isin(selected_years)].round(1).to_string(index=False))

# Calculate change from 1991 to 2025
print("\nChange from 1991 to 2025 (percentage points):")
for country in focus["Country Name"]:
    start = focus.loc[focus["Country Name"] == country, "1991"].values[0]
    end   = focus.loc[focus["Country Name"] == country, "2025"].values[0]
    if pd.notna(start) and pd.notna(end):
        change = end - start
        print(f"{country:25s}: {start:5.1f}% → {end:5.1f}%   ({change:+.1f} pp)")

# -------------------------------------------------
# 3. Which country has the highest or lowest result?
# -------------------------------------------------
print("\n\n=== 3. HIGHEST AND LOWEST (2025) ===")

latest = df[["Country Name", "Country Code", "2025"]].dropna()
latest = latest.sort_values("2025")

print("\nLowest 8 (best performance):")
print(latest.head(8).to_string(index=False))

print("\nHighest 8 (worst performance):")
print(latest.tail(8).to_string(index=False))

# Pakistan rank
pak_rank = (latest["2025"] < pak_val).sum() + 1
total_with_data = len(latest)
print(f"\nPakistan rank in 2025: {pak_rank} out of {total_with_data} entities")

# -------------------------------------------------
# 4. Are two things linked in the data?
#    (Simple example: link between starting level and improvement)
# -------------------------------------------------
print("\n\n=== 4. POSSIBLE LINKS ===")

# Example: Is higher starting vulnerable employment linked to bigger decline?
link_df = df[["Country Name", "Country Code", "1991", "2025"]].dropna()
link_df["Change"] = link_df["2025"] - link_df["1991"]

# Correlation between 1991 level and the change
corr = link_df["1991"].corr(link_df["Change"])
print(f"Correlation between 1991 level and change (1991→2025): {corr:.3f}")
print("(Negative correlation means countries that started higher tended to improve more)")

print("\nCountries with biggest improvement (largest decline):")
biggest_improve = link_df.sort_values("Change").head(8)
print(biggest_improve[["Country Name", "1991", "2025", "Change"]].round(1).to_string(index=False))

print("\nCountries with least improvement (or increase):")
least_improve = link_df.sort_values("Change", ascending=False).head(8)
print(least_improve[["Country Name", "1991", "2025", "Change"]].round(1).to_string(index=False))