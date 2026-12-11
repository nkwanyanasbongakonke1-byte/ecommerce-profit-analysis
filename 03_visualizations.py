import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter

os.makedirs("charts", exist_ok=True)
sns.set_theme(style="whitegrid")
k_fmt = FuncFormatter(lambda x, pos: f"${x/1000:,.0f}K")

df = pd.read_csv("superstore_clean.csv", parse_dates=["Order Date", "Ship Date"])

# 1. Category Sales vs. Profit
cat = df.groupby("Category", as_index=False)[["Sales", "Profit"]].sum()
cat_melted = cat.melt(id_vars="Category", value_vars=["Sales", "Profit"], var_name="Metric", value_name="Amount")

plt.figure(figsize=(8, 5))
sns.barplot(data=cat_melted, x="Category", y="Amount", hue="Metric", palette=["#2b6cb0", "#38a169"])
plt.gca().yaxis.set_major_formatter(k_fmt)
plt.title("Total Sales vs. Profit by Category", fontsize=14, fontweight="bold")
plt.xlabel("")
plt.ylabel("Amount (USD)")
plt.tight_layout()
plt.savefig("charts/01_category_sales_vs_profit.png", dpi=300)
plt.close()

# 2. Profit by Sub-Category (highlighting losses)
sub = df.groupby("Sub-Category", as_index=False)["Profit"].sum().sort_values("Profit")
sub["Status"] = sub["Profit"].apply(lambda x: "Profitable" if x >= 0 else "Loss")

plt.figure(figsize=(9, 6))
sns.barplot(data=sub, x="Profit", y="Sub-Category", hue="Status", palette={"Profitable": "#2b6cb0", "Loss": "#d9534f"}, legend=False)
plt.axvline(0, color="black", linewidth=1)
plt.gca().xaxis.set_major_formatter(k_fmt)
plt.title("Total Profit by Sub-Category (2015–2018)", fontsize=14, fontweight="bold")
plt.xlabel("Total Profit (USD)")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/02_subcategory_profit.png", dpi=300)
plt.close()

# 3. Discount vs. Profit Scatterplot
df["Discount Tier"] = pd.cut(
    df["Discount"],
    bins=[-0.01, 0, 0.2, 1.0],
    labels=["No Discount (0%)", "Low (1-20%)", "Heavy (>20%)"]
)
dollar_fmt = FuncFormatter(lambda x, pos: f"${x:,.0f}")

plt.figure(figsize=(8, 5))
sns.boxplot(
    data=df,
    x="Discount Tier",
    y="Profit",
    hue="Discount Tier",
    palette=["#38a169", "#2b6cb0", "#d9534f"],
    showfliers=False,
    legend=False
)
plt.axhline(0, color="black", linestyle="--", linewidth=1)
plt.gca().yaxis.set_major_formatter(dollar_fmt)
plt.title("Order Profit Distribution by Discount Tier (Outliers Hidden)", fontsize=13, fontweight="bold")
plt.xlabel("Discount Tier")
plt.ylabel("Profit (USD)")
plt.tight_layout()
plt.savefig("charts/03_discount_vs_profit.png", dpi=300)
plt.close()

# 4. Monthly Sales & Profit Trend
df["YearMonth"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
monthly = df.groupby("YearMonth", as_index=False)[["Sales", "Profit"]].sum()

plt.figure(figsize=(10, 5))
sns.lineplot(data=monthly, x="YearMonth", y="Sales", label="Sales", color="#2b6cb0", linewidth=2)
sns.lineplot(data=monthly, x="YearMonth", y="Profit", label="Profit", color="#38a169", linewidth=2)
plt.gca().yaxis.set_major_formatter(k_fmt)
plt.title("Monthly Sales & Profit Trend (2015–2018)", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Amount (USD)")
plt.tight_layout()
plt.savefig("charts/04_monthly_sales_trend.png", dpi=300)
plt.close()

print("All 4 charts saved inside charts/ successfully!")