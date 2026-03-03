import pandas as pd
import numpy as np

# Load cleaned data
df = pd.read_csv("data/clean_market_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Sort data
df = df.sort_values(by=["Asset", "Date"])

# Calculate log returns
df["Log_Return"] = np.log(
    df["Price"] / df.groupby("Asset")["Price"].shift(1)
)

df.dropna(inplace=True)

# Monte Carlo settings
days = 252
simulations = 10000

results = []

for asset in df["Asset"].unique():
    asset_data = df[df["Asset"] == asset]

    mean_return = asset_data["Log_Return"].mean()
    std_dev = asset_data["Log_Return"].std()
    last_price = asset_data["Price"].iloc[-1]

    simulated_prices = np.zeros(simulations)

    for i in range(simulations):
        price = last_price
        for _ in range(days):
            price *= np.exp(mean_return + std_dev * np.random.normal())
        simulated_prices[i] = price

    # 95% VaR
    VaR_95 = np.percentile(simulated_prices, 5)

    results.append({
        "Asset": asset,
        "Mean_Return": mean_return,
        "Volatility": std_dev,
        "VaR_95": VaR_95
    })

# Convert results to DataFrame
results_df = pd.DataFrame(results)

# Save results
results_df.to_csv("outputs/portfolio_risk_metrics.csv", index=False)

print("Monte Carlo simulation completed for all assets.")
print(results_df)
