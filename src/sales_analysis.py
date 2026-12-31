
import pandas as pd
from pathlib import Path

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Read cleaned dataset
file_path = (
    project_folder / "data" / "cleaned"
    / "clean_sales_transactions.csv"
)

df = pd.read_csv(file_path)

# Convert date column into date format
df["date"] = pd.to_datetime(df["date"])

print("========== RETAILBRAIN AI ==========")
print("SALES PERFORMANCE ANALYSIS")

# 1. Total sales
total_sales = df["net_sales_inr"].sum()

print("\n1. Total Sales:")
print("Rs.", total_sales)

# 2. Total quantity sold
total_quantity = df["quantity"].sum()

print("\n2. Total Quantity Sold:")
print(total_quantity)

# 3. Store-wise sales
print("\n3. Store-wise Sales:")

store_sales = df.groupby("store_name").agg(
    total_sales=("net_sales_inr", "sum"),
    total_quantity=("quantity", "sum"),
    total_records=("transaction_id", "count")
)

print(store_sales)

# 4. Product-wise sales
print("\n4. Product-wise Sales:")

product_sales = df.groupby("product").agg(
    total_sales=("net_sales_inr", "sum"),
    total_quantity=("quantity", "sum")
)

print(product_sales.sort_values(
    by="total_quantity", ascending=False
))

# 5. Best-selling product by quantity
best_product = product_sales["total_quantity"].idxmax()

print("\n5. Best-selling Product:")
print(best_product)

# 6. Lowest-selling product by quantity
lowest_product = product_sales["total_quantity"].idxmin()

print("\n6. Lowest-selling Product:")
print(lowest_product)

# 7. Daily sales
print("\n7. Daily Sales:")

daily_sales = df.groupby("date")["net_sales_inr"].sum()

print(daily_sales)

print("\n========== ANALYSIS COMPLETED ==========")
