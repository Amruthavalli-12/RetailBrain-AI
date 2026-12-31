
import pandas as pd
import math
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

sales_file = (
    project_folder / "data" / "cleaned"
    / "clean_sales_transactions.csv"
)

sales = pd.read_csv(sales_file)

# Convert date column
sales["date"] = pd.to_datetime(sales["date"])

# Exclude special event orders
regular_sales = sales[
    sales["order_type"] != "College Event"
]

# Calculate regular sales for each shop and product
demand = regular_sales.groupby(
    ["store_name", "product"]
)["quantity"].sum().reset_index()

# Calculate number of days in the dataset
total_days = sales["date"].nunique()

# Calculate average daily demand
demand["average_daily_demand"] = (
    demand["quantity"] / total_days
)

# Assume Nisha wants to plan stock for 2 days
stock_days = 2

# Calculate recommended stock
demand["recommended_stock"] = demand[
    "average_daily_demand"
].apply(
    lambda x: math.ceil(x * stock_days)
)

print("========== INVENTORY RECOMMENDATION ==========")

print(
    demand.to_string(
        index=False,
        formatters={
            "average_daily_demand": "{:.2f}".format
        }
    )
)

print("\nStock planning period:", stock_days, "days")

print("\n========== RECOMMENDATION COMPLETED ==========")
