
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

# Separate first week and second week
week1 = sales[
    (sales["date"] >= "2026-12-01") &
    (sales["date"] <= "2026-12-07")
]

week2 = sales[
    (sales["date"] >= "2026-12-08") &
    (sales["date"] <= "2026-12-14")
]

# Filter Whole-Wheat Bread
week1_wheat = week1[
    week1["product"] == "Whole-Wheat Bread"
]

week2_wheat = week2[
    week2["product"] == "Whole-Wheat Bread"
]

# Calculate sales and quantity
week1_sales = week1_wheat["net_sales_inr"].sum()
week2_sales = week2_wheat["net_sales_inr"].sum()

week1_quantity = week1_wheat["quantity"].sum()
week2_quantity = week2_wheat["quantity"].sum()

print("========== WHOLE-WHEAT BREAD TREND ==========")

print("\nWEEK 1 (1 Dec - 7 Dec)")
print("Quantity sold:", week1_quantity)
print("Sales: Rs.", week1_sales)

print("\nWEEK 2 (8 Dec - 14 Dec)")
print("Quantity sold:", week2_quantity)
print("Sales: Rs.", week2_sales)

print("\n========== COMPARISON ==========")

quantity_difference = week2_quantity - week1_quantity
sales_difference = week2_sales - week1_sales

print("Quantity difference:", quantity_difference)
print("Sales difference: Rs.", sales_difference)

if quantity_difference < 0:
    print("Whole-Wheat Bread quantity decreased in Week 2.")
elif quantity_difference > 0:
    print("Whole-Wheat Bread quantity increased in Week 2.")
else:
    print("Whole-Wheat Bread quantity remained the same.")

print("\n========== ANALYSIS COMPLETED ==========")
