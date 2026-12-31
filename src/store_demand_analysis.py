
import pandas as pd
from pathlib import Path

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Load cleaned dataset
sales_file = (
    project_folder / "data" / "cleaned"
    / "clean_sales_transactions.csv"
)

sales = pd.read_csv(sales_file)

# Convert date column
sales["date"] = pd.to_datetime(sales["date"])

# Count the number of unique days
total_days = sales["date"].nunique()

# Calculate total quantity for each shop and product
demand = sales.groupby(
    ["store_name", "product"]
)["quantity"].sum().reset_index()

# Calculate average daily demand
demand["average_daily_demand"] = (
    demand["quantity"] / total_days
)

print("========== STORE-WISE DAILY DEMAND ==========")

print(
    demand.to_string(
        index=False,
        formatters={
            "average_daily_demand": "{:.2f}".format
        }
    )
)

print("\n========== ANALYSIS COMPLETED ==========")

