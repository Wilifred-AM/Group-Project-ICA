import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

# -------------------------------------------------
# 1. Load and prepare the data
# -------------------------------------------------
df = pd.read_csv("API_SL.EMP.VULN.ZS_DS2_en_csv_v2_64161.csv", skiprows=4)

# Focus on Pakistan, South Asia, and World
codes = ["PAK", "SAS", "WLD"]
focus = df[df["Country Code"].isin(codes)].copy()

years = [str(y) for y in range(1991, 2026)]
long_df = focus.melt(
    id_vars=["Country Name", "Country Code"],
    value_vars=years,
    var_name="Year",
    value_name="Vulnerable_Employment"
)
long_df["Year"] = long_df["Year"].astype(int)
long_df = long_df.dropna()

print("Data prepared successfully.")
print(long_df.groupby("Country Name")["Year"].agg(["min", "max", "count"]))

# -------------------------------------------------
# 2. What are we trying to estimate?
# -------------------------------------------------
print("\n=== PREDICTIVE GOAL ===")
print("We want to estimate how Pakistan’s vulnerable employment rate")
print("is likely to change in the next few years, and compare the")
print("projected path with South Asia and the World.")

# -------------------------------------------------
# 3. Simple Linear Trend Model for each series
# -------------------------------------------------
def fit_and_predict(country_name, train_end=2018, forecast_years=5):
    """
    Fit a linear trend on data up to train_end,
    test on later years, then forecast forward.
    """
    data = long_df[long_df["Country Name"] == country_name].copy()
    data = data.sort_values("Year")
    
    # Split into train and test
    train = data[data["Year"] <= train_end]
    test  = data[data["Year"] > train_end]
    
    X_train = train[["Year"]]
    y_train = train["Vulnerable_Employment"]
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Performance on test set (if available)
    if len(test) > 0:
        X_test = test[["Year"]]
        y_test = test["Vulnerable_Employment"]
        y_pred_test = model.predict(X_test)
        mae = mean_absolute_error(y_test, y_pred_test)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
    else:
        mae, rmse = None, None
    
    # Forecast future years
    last_year = data["Year"].max()
    future_years = np.arange(last_year + 1, last_year + 1 + forecast_years).reshape(-1, 1)
    future_pred = model.predict(future_years)
    
    # Also get fitted values for the whole period
    all_years = data[["Year"]]
    fitted = model.predict(all_years)
    
    return {
        "model": model,
        "slope": model.coef_[0],
        "intercept": model.intercept_,
        "mae": mae,
        "rmse": rmse,
        "future_years": future_years.flatten(),
        "future_pred": future_pred,
        "historical_years": data["Year"].values,
        "historical_values": data["Vulnerable_Employment"].values,
        "fitted": fitted
    }

# -------------------------------------------------
# 4. Run the model for Pakistan, South Asia, World
# -------------------------------------------------
results = {}
for country in ["Pakistan", "South Asia", "World"]:
    results[country] = fit_and_predict(country, train_end=2018, forecast_years=5)

# -------------------------------------------------
# 5. Show model results and accuracy
# -------------------------------------------------
print("\n=== MODEL RESULTS (Linear Trend) ===")
print(f"{'Country':15s} {'Slope (pp/year)':18s} {'Test MAE':12s} {'Test RMSE':12s}")
print("-" * 60)

for country, res in results.items():
    slope = res["slope"]
    mae = f"{res['mae']:.2f}" if res["mae"] is not None else "N/A"
    rmse = f"{res['rmse']:.2f}" if res["rmse"] is not None else "N/A"
    print(f"{country:15s} {slope:+.3f}             {mae:12s} {rmse:12s}")

print("\nInterpretation of slope:")
print("  Negative slope = rate is declining over time")
print("  Larger negative number = faster improvement")

# -------------------------------------------------
# 6. Show the forecasts
# -------------------------------------------------
print("\n=== FORECAST FOR NEXT 5 YEARS ===")
print(f"{'Year':6s} {'Pakistan':12s} {'South Asia':12s} {'World':12s}")
print("-" * 45)

future_years = results["Pakistan"]["future_years"]
for i, year in enumerate(future_years):
    pak = results["Pakistan"]["future_pred"][i]
    sas = results["South Asia"]["future_pred"][i]
    wld = results["World"]["future_pred"][i]
    print(f"{year:6d} {pak:10.1f}%   {sas:10.1f}%   {wld:10.1f}%")

# -------------------------------------------------
# 7. Important limits of the model (required by guide)
# -------------------------------------------------
print("\n=== WHAT THE MODEL CANNOT TELL US ===")
print("""
- This is only a simple linear trend. Real change may speed up or slow down.
- It does not include economic shocks, policy changes, or COVID-type events.
- Past performance does not guarantee future results.
- The model assumes the same average yearly change will continue.
- It cannot explain *why* the rate is changing.
- Forecasts become less reliable the further into the future we go.
""")

# -------------------------------------------------
# 8. Optional: Simple visualization
# -------------------------------------------------
plt.figure(figsize=(11, 6))

colors = {"Pakistan": "green", "South Asia": "orange", "World": "blue"}

for country, res in results.items():
    # Historical
    plt.plot(res["historical_years"], res["historical_values"], 
             label=f"{country} (actual)", color=colors[country], linewidth=2)
    # Fitted line
    plt.plot(res["historical_years"], res["fitted"], 
             linestyle="--", color=colors[country], alpha=0.7)
    # Forecast
    plt.plot(res["future_years"], res["future_pred"], 
             linestyle=":", color=colors[country], linewidth=2)

plt.title("Vulnerable Employment Rate – Actual Trend + Linear Forecast", fontsize=14)
plt.xlabel("Year")
plt.ylabel("Vulnerable Employment (% of total employment)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()