import pandas as pd
import matplotlib.pyplot as plt

# Load risk metrics
risk_df = pd.read_csv("outputs/portfolio_risk_metrics.csv")

# 1. Volatility Bar Chart
plt.figure()
plt.bar(risk_df["Asset"], risk_df["Volatility"])
plt.title("Asset Volatility Comparison")
plt.xlabel("Asset")
plt.ylabel("Volatility")
plt.show()

# 2. VaR Bar Chart
plt.figure()
plt.bar(risk_df["Asset"], risk_df["VaR_95"])
plt.title("Value at Risk (95%)")
plt.xlabel("Asset")
plt.ylabel("VaR")
plt.show()
