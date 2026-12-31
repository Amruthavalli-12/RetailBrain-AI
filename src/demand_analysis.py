
import pandas as pd
from pathlib import Path

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Load cleaned sales data
sales_file = (
    project_folder / "data" / "cleaned"
    / "clean_sales_transactions.csv"
)

sales = pd.read_csv(sales_file)

# Convert date column
sales["date"] = pd.to_datetime(sales["date"])

print("========== PRODUCT DEMAND ANALYSIS ==========")

# Calculate total quantity sold by each product
product_demand = sales.groupby(
    "product"
)["quantity"].sum().sort_values(ascending=False)

print("\n1. Total Product Demand:")
print(product_demand)

# Calculate average daily quantity by product
daily_demand = sales.groupby(
    ["date", "product"]
)["quantity"].sum().reset_index()

average_demand = daily_demand.groupby(
    "product"
)["quantity"].mean().sort_values(ascending=False)

print("\n2. Average Daily Demand:")
print(average_demand.round(2))

# Calculate demand separately for each shop
store_demand = sales.groupby(
    ["store_name", "product"]
)["quantity"].sum().reset_index()

print("\n3. Store-wise Product Demand:")
print(store_demand.to_string(index=False))

print("\n========== DEMAND ANALYSIS COMPLETED ==========")
