
import pandas as pd
import math
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

# Load cleaned sales data
sales_file = (
    project_folder / "data" / "cleaned"
    / "clean_sales_transactions.csv"
)

sales = pd.read_csv(sales_file)

sales["date"] = pd.to_datetime(sales["date"])

# Remove special event orders
regular_sales = sales[
    sales["order_type"] != "College Event"
]

# Calculate regular demand
demand = regular_sales.groupby(
    ["store_name", "product"]
)["quantity"].sum().reset_index()

total_days = sales["date"].nunique()

demand["average_daily_demand"] = (
    demand["quantity"] / total_days
)

# Two-day stock target
demand["recommended_stock"] = demand[
    "average_daily_demand"
].apply(lambda x: math.ceil(x * 2))

# Load current inventory
stock_file = (
    project_folder / "data" / "inventory"
    / "current_stock.csv"
)

stock = pd.read_csv(stock_file)

# Combine demand and current inventory
result = pd.merge(
    demand,
    stock,
    on=["store_name", "product"],
    how="left"
)

# Calculate additional quantity to order
result["order_quantity"] = (
    result["recommended_stock"] - result["current_stock"]
).clip(lower=0)

print("========== PURCHASE ORDER RECOMMENDATION ==========")

print(
    result[[
        "store_name",
        "product",
        "recommended_stock",
        "current_stock",
        "order_quantity"
    ]].to_string(index=False)
)

print("\n========== PURCHASE ORDER COMPLETED ==========")
# Save purchase order to CSV

output_folder = project_folder / "reports"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "purchase_order.csv"

result[[
    "store_name",
    "product",
    "recommended_stock",
    "current_stock",
    "order_quantity"
]].to_csv(output_file, index=False)

print("\nPurchase order saved successfully!")
print("File location:", output_file)