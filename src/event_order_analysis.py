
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

# Separate event orders and regular orders
event_sales = sales[
    sales["order_type"] == "College Event"
]

regular_sales = sales[
    sales["order_type"] != "College Event"
]

print("========== COLLEGE EVENT ANALYSIS ==========")

print("\n1. Event Order Details:")
print(event_sales[[
    "date",
    "store_name",
    "product",
    "quantity",
    "net_sales_inr",
    "event_name"
]].to_string(index=False))

print("\n2. Event Sales Summary:")
print("Event quantity:", event_sales["quantity"].sum())
print("Event sales: Rs.", event_sales["net_sales_inr"].sum())

print("\n3. Regular Sales by Shop:")

regular_summary = regular_sales.groupby(
    "store_name"
).agg(
    total_sales=("net_sales_inr", "sum"),
    total_quantity=("quantity", "sum")
)

print(regular_summary)

print("\n4. Total Sales by Shop (Including Event):")

total_summary = sales.groupby(
    "store_name"
).agg(
    total_sales=("net_sales_inr", "sum"),
    total_quantity=("quantity", "sum")
)

print(total_summary)

print("\n========== EVENT ANALYSIS COMPLETED ==========")
