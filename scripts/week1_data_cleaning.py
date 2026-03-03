import pandas as pd

df = pd.read_csv("data/market_data.csv")

df["Date"] = pd.to_datetime(df["Date"])

df.sort_values(by=["Asset", "Date"], inplace=True)

df.ffill(inplace=True)


df.to_csv("data/clean_market_data.csv", index=False)

print("Cleaned data saved!")
