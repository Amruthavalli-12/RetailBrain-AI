
import pandas as pd
from pathlib import Path

# Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Load sales dataset
file_path = project_folder / "data" / "raw_sales_transactions.csv"

df = pd.read_csv(file_path)

print("========== DATA VALIDATION REPORT ==========")

# 1. Check duplicate record IDs
print("\n1. Duplicate Record IDs:")
print(df[df["record_id"].duplicated(keep=False)])

# 2. Check duplicate transaction IDs
print("\n2. Duplicate Transaction IDs:")
duplicates = df[df.duplicated(
    subset=["transaction_id"], keep=False
)]

print(duplicates[
    ["record_id", "transaction_id", "customer_id",
     "product", "quantity", "record_status"]
])

# 3. Check missing values
print("\n3. Missing Values:")
print(df.isnull().sum())

# 4. Check zero or negative quantities
print("\n4. Invalid Quantities:")
invalid_quantity = df[df["quantity"] <= 0]
print(invalid_quantity)

# 5. Check negative prices
print("\n5. Invalid Unit Prices:")
invalid_price = df[df["unit_price_inr"] < 0]
print(invalid_price)

# 6. Validate sales calculation
print("\n6. Incorrect Net Sales Calculations:")

expected_sales = (
    df["quantity"] * df["unit_price_inr"]
    - df["discount_inr"]
)

incorrect_sales = df[
    df["net_sales_inr"] != expected_sales
]

print(incorrect_sales)

# 7. Check invalid dates
print("\n7. Invalid Dates:")

df["date"] = pd.to_datetime(df["date"], errors="coerce")

invalid_dates = df[df["date"].isnull()]
print(invalid_dates)

print("\n========== VALIDATION COMPLETED ==========")
