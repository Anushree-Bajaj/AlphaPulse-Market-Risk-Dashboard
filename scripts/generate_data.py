import pandas as pd
import numpy as np

np.random.seed(42)

# Date range
dates = pd.date_range(start="2019-01-01", end="2024-12-31", freq="B")

assets = {
    "AAPL": 150,
    "MSFT": 280,
    "JNJ": 160,
    "XOM": 90,
    "BTC": 30000
}

all_data = []

for asset, start_price in assets.items():
    price = start_price
    for date in dates:
        daily_change = np.random.normal(0, 0.01)
        price = price * (1 + daily_change)
        all_data.append([date, round(price, 2), asset])

df = pd.DataFrame(all_data, columns=["Date", "Price", "Asset"])

df.to_csv("data/market_data.csv", index=False)

print("Dataset generated successfully!")

