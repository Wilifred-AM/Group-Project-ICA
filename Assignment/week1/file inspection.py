import pandas as pd

df = pd.read_csv("API_SL.EMP.VULN.ZS_DS2_en_csv_v2_64161.csv", skiprows=4)  # skip the header rows
print(df.shape)
print(df.columns.tolist())
print(df.head())
print(df.info())
print(df.isna().sum().sum())  # total missing values
pak = df[df["Country Code"] == "PAK"].copy()
print(pak)

# Quick view of recent years
years = [str(y) for y in range(2010, 2026)]
print(pak[years].T)

# Neighbors / region / world for context
codes = ["PAK", "IND", "BGD", "AFG", "SAS", "WLD", "CHN"]
comp = df[df["Country Code"].isin(codes)][["Country Name", "Country Code"] + years]
print(comp)
