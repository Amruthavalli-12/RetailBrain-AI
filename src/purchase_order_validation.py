import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

# Load purchase order
file_path = project_folder / "reports" / "purchase_order.csv"

order = pd.read_csv(file_path)

print("========== PURCHASE ORDER VALIDATION ==========")

# 1. Check missing values
print("\n1. Missing values:")
print(order.isnull().sum())

# 2. Check negative order quantities
negative_orders = order[order["order_quantity"] < 0]

print("\n2. Negative order quantities:")
print(len(negative_orders))

# 3. Check duplicate combinations
duplicates = order.duplicated(
    subset=["store_name", "product"]
)

print("\n3. Duplicate store-product combinations:")
print(duplicates.sum())

# 4. Check number of products per store
print("\n4. Products per store:")
print(order.groupby("store_name")["product"].nunique())

# 5. Calculate total order quantity
total_order = order["order_quantity"].sum()

print("\n5. Total order quantity:")
print(total_order)

print("\n========== VALIDATION COMPLETED ==========")
