import pandas as pd
import numpy as np

# Load cleaned data
df = pd.read_csv("data/clean_market_data.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Sort for time series
df = df.sort_values(by=["Asset", "Date"])

# --- FIXED LOG RETURN CALCULATION ---
df["Log_Return"] = np.log(
    df["Price"] / df.groupby("Asset")["Price"].shift(1)
)

df.dropna(inplace=True)

# --- VOLATILITY (RISK) ---
asset_volatility = df.groupby("Asset")["Log_Return"].std()
print("\nDaily Volatility:")
print(asset_volatility)

# --- MONTE CARLO SIMULATION (ONE ASSET) ---
asset_name = "AAPL"
asset_data = df[df["Asset"] == asset_name]

mean_return = asset_data["Log_Return"].mean()
std_dev = asset_data["Log_Return"].std()

days = 252
simulations = 10000

simulated_prices = np.zeros(simulations)
last_price = asset_data["Price"].iloc[-1]

for i in range(simulations):
    price = last_price
    for _ in range(days):
        price *= np.exp(mean_return + std_dev * np.random.normal())
    simulated_prices[i] = price

# --- VALUE AT RISK ---
VaR_95 = np.percentile(simulated_prices, 5)

print(f"\n95% Value at Risk for {asset_name}: {VaR_95:.2f}")
