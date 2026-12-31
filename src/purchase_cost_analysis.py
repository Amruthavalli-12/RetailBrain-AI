import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

# Load purchase order
order_file = project_folder / "reports" / "purchase_order.csv"
order = pd.read_csv(order_file)

# Product prices
product_prices = {
    "Milk Bread": 40,
    "Whole-Wheat Bread": 55,
    "White Bread": 38,
    "Pav Bun": 25,
    "Sweet Bun": 20
}

# Add unit price
order["unit_price"] = order["product"].map(product_prices)

# Calculate purchase cost
order["total_cost"] = (
    order["order_quantity"] * order["unit_price"]
)

print("========== PURCHASE COST ANALYSIS ==========")

print(order[[
    "store_name",
    "product",
    "order_quantity",
    "unit_price",
    "total_cost"
]].to_string(index=False))

# Calculate shop-wise cost
print("\n========== SHOP-WISE PURCHASE COST ==========")

shop_cost = order.groupby("store_name")["total_cost"].sum()

print(shop_cost)

# Calculate overall cost
grand_total = order["total_cost"].sum()

print("\n========== TOTAL PURCHASE COST ==========")
print("Rs.", grand_total)

# Save cost report
output_file = project_folder / "reports" / "purchase_cost_report.csv"

order.to_csv(output_file, index=False)

print("\nPurchase cost report saved successfully!")
print("File location:", output_file)