
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

sales_file = (
    project_folder / "data" / "cleaned"
    / "clean_sales_transactions.csv"
)

sales = pd.read_csv(sales_file)

sales["date"] = pd.to_datetime(sales["date"])

# Separate regular sales from special event orders
regular_sales = sales[
    sales["order_type"] != "College Event"
]

# Calculate regular product demand for each shop
regular_demand = regular_sales.groupby(
    ["store_name", "product"]
)["quantity"].sum().reset_index()

# Calculate average regular daily demand
total_days = sales["date"].nunique()

regular_demand["average_daily_demand"] = (
    regular_demand["quantity"] / total_days
)

print("========== NORMAL DEMAND ANALYSIS ==========")

print("\nRegular Demand by Shop and Product:")

print(
    regular_demand.to_string(
        index=False,
        formatters={
            "average_daily_demand": "{:.2f}".format
        }
    )
)

print("\n========== ANALYSIS COMPLETED ==========")
