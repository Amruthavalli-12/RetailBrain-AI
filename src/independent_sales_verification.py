import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

# Load cleaned dataset independently
file_path = (
    project_folder / "data" / "cleaned"
    / "clean_sales_transactions.csv"
)

df = pd.read_csv(file_path)

print("========== INDEPENDENT SALES VERIFICATION ==========")

# 1. Verify overall sales
total_sales = df["net_sales_inr"].sum()
total_quantity = df["quantity"].sum()
total_records = len(df)

print("\n1. Overall Sales Verification")
print("Total Sales:", total_sales)
print("Total Quantity:", total_quantity)
print("Total Records:", total_records)

# 2. Verify store-wise sales
store_summary = df.groupby("store_name").agg(
    sales=("net_sales_inr", "sum"),
    quantity=("quantity", "sum")
)

print("\n2. Store-wise Verification")
print(store_summary)

# 3. Verify product-wise quantity
product_summary = df.groupby("product")["quantity"].sum()

print("\n3. Product-wise Quantity Verification")
print(product_summary)

# 4. Check transaction uniqueness
unique_transactions = df["transaction_id"].nunique()

print("\n4. Transaction Uniqueness")
print("Total Transaction IDs:", unique_transactions)

# 5. Compare with reported results
print("\n5. Final Verification")

assert total_sales == 140974, "Sales total mismatch!"
assert total_quantity == 3801, "Quantity mismatch!"
assert total_records == 1176, "Record count mismatch!"
assert unique_transactions == 1176, "Duplicate transaction detected!"

assert store_summary.loc["College Road Shop", "sales"] == 77575
assert store_summary.loc["Residential Colony Shop", "sales"] == 63399

print("Overall sales verification: PASSED")
print("Quantity verification: PASSED")
print("Record count verification: PASSED")
print("Transaction uniqueness: PASSED")
print("Store-wise sales verification: PASSED")

print("\n========== VERIFICATION COMPLETED ==========")