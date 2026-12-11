import pandas as pd

df = pd.read_csv("superstore_clean.csv", parse_dates=["Order Date", "Ship Date"])

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
overall_margin = (total_profit / total_sales) * 100
total_orders = df["Order ID"].nunique()
return_rate = df["Is Returned"].mean() * 100

print("=== HEADLINE KPIs ===")
print(f"Total Sales:    ${total_sales:,.2f}")
print(f"Total Profit:   ${total_profit:,.2f}")
print(f"Overall Margin: {overall_margin:.2f}%")
print(f"Unique Orders:  {total_orders:,}")
print(f"Return Rate:    {return_rate:.2f}% of line items")

print("\n=== CATEGORY PERFORMANCE ===")
cat = df.groupby("Category")[["Sales", "Profit"]].sum()
cat["Margin (%)"] = (cat["Profit"] / cat["Sales"]) * 100
print(cat.sort_values("Profit", ascending=False).round(2))

print("\n=== BOTTOM 5 SUB-CATEGORIES BY PROFIT ===")
sub = df.groupby("Sub-Category")[["Sales", "Profit"]].sum()
sub["Margin (%)"] = (sub["Profit"] / sub["Sales"]) * 100
print(sub.sort_values("Profit").head(5).round(2))

print("\n=== DISCOUNT IMPACT ON PROFIT ===")
df["Discount Tier"] = pd.cut(
    df["Discount"],
    bins=[-0.01, 0, 0.2, 1.0],
    labels=["No Discount (0%)", "Low (1-20%)", "Heavy (>20%)"]
)
disc = df.groupby("Discount Tier", observed=False).agg(
    Line_Items=("Sales", "count"),
    Avg_Profit=("Profit", "mean"),
    Total_Profit=("Profit", "sum")
)
print(disc.round(2))