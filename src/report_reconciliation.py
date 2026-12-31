
import pandas as pd
from pathlib import Path

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Load cleaned transactions
sales_file = (
    project_folder / "data" / "cleaned"
    / "clean_sales_transactions.csv"
)

sales = pd.read_csv(sales_file)

# Load daily report status
report_file = (
    project_folder / "data" / "daily_report_status.csv"
)

reports = pd.read_csv(report_file)

# Convert sales dates
sales["date"] = pd.to_datetime(sales["date"])

reports["report_date"] = pd.to_datetime(
    reports["report_date"]
)

# Calculate actual sales for each store and date
actual_sales = sales.groupby(
    ["date", "store_id"]
)["net_sales_inr"].sum().reset_index()

actual_sales.rename(
    columns={
        "net_sales_inr": "actual_sales_inr"
    },
    inplace=True
)

# Compare actual sales with daily reports
comparison = pd.merge(
    reports,
    actual_sales,
    left_on=["report_date", "store_id"],
    right_on=["date", "store_id"],
    how="left"
)

# Fill missing actual transaction totals with zero
comparison["actual_sales_inr"] = (
    comparison["actual_sales_inr"].fillna(0)
)

# Calculate difference only for received reports
comparison["difference_inr"] = (
    comparison["actual_sales_inr"]
    - comparison["reported_net_sales_inr"]
)

print("========== DAILY REPORT RECONCILIATION ==========")

print("\n1. Report Status Summary:")
print(reports["report_status"].value_counts())

print("\n2. Missing Reports:")
print(comparison[
    comparison["report_status"] == "Missing"
][[
    "report_date", "store_name", "report_status",
    "actual_sales_inr"
]])

print("\n3. Confirmed Zero Sales Reports:")
print(comparison[
    (comparison["report_status"] == "Received")
    & (comparison["reported_net_sales_inr"] == 0)
][[
    "report_date", "store_name",
    "reported_net_sales_inr", "actual_sales_inr"
]])

print("\n4. Report and Transaction Comparison:")
print(comparison[[
    "report_date", "store_name", "report_status",
    "reported_net_sales_inr", "actual_sales_inr",
    "difference_inr"
]].to_string(index=False))

print("\n========== RECONCILIATION COMPLETED ==========")
