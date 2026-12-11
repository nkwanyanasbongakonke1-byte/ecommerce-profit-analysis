import pandas as pd

# 1. Load raw CSV
raw_df = pd.read_csv("superstore.csv", encoding="latin1")

# 2. Separate stacked tables: Orders vs. Returns
returned_ids = raw_df.loc[raw_df["Row ID"] == "Yes", "Order ID"].unique()
orders = raw_df[raw_df["Order Date"].notna()].copy()

# 3. Clean data types & remove any duplicate order rows
orders = orders.drop_duplicates()
orders["Row ID"] = orders["Row ID"].astype(int)
orders["Quantity"] = orders["Quantity"].astype(int)
orders["Order Date"] = pd.to_datetime(orders["Order Date"])
orders["Ship Date"] = pd.to_datetime(orders["Ship Date"])

# 4. Feature engineering (business metrics)
orders["Profit Margin (%)"] = (orders["Profit"] / orders["Sales"]) * 100
orders["Shipping Days"] = (orders["Ship Date"] - orders["Order Date"]).dt.days
orders["Is Returned"] = orders["Order ID"].isin(returned_ids)

# 5. Save cleaned dataset
orders.to_csv("superstore_clean.csv", index=False)
print("Clean shape:", orders.shape)
print("Duplicate rows remaining:", orders.duplicated().sum())
print("Date range:", orders["Order Date"].min().date(), "to", orders["Order Date"].max().date())
print("Returned line items:", orders["Is Returned"].sum())
print("Saved superstore_clean.csv successfully!")