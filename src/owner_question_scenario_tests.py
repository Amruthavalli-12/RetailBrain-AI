import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

sales_file = (
    project_folder / "data" / "cleaned"
    / "clean_sales_transactions.csv"
)

report_file = (
    project_folder / "data"
    / "daily_report_status.csv"
)

sales = pd.read_csv(sales_file)
reports = pd.read_csv(report_file)

sales["date"] = pd.to_datetime(sales["date"])
reports["report_date"] = pd.to_datetime(
    reports["report_date"]
)

print("========== SHOP OWNER SCENARIO TESTS ==========")

# QUESTION 1: Should event orders be included in regular demand?

event_sales = sales[
    sales["order_type"] == "College Event"
]

regular_sales = sales[
    sales["order_type"] != "College Event"
]

print("\n1. EVENT ORDER TEST")

print("Event quantity:", event_sales["quantity"].sum())
print("Event sales:", event_sales["net_sales_inr"].sum())

print("Regular sales:", regular_sales["net_sales_inr"].sum())

# QUESTION 2: Is a missing report equal to zero sales?

missing_report = reports[
    (reports["store_id"] == "STORE01") &
    (reports["report_status"] == "Missing")
]

print("\n2. MISSING REPORT TEST")

for _, row in missing_report.iterrows():

    actual_sales = sales[
        (sales["store_id"] == row["store_id"]) &
        (sales["date"] == row["report_date"])
    ]["net_sales_inr"].sum()

    print("Report status:", row["report_status"])
    print("Actual transaction sales:", actual_sales)

# QUESTION 3: Are similar purchases genuine?

similar_purchases = sales[
    sales["transaction_id"].isin(
        ["TX01218", "TX01219"]
    )
]

print("\n3. SIMILAR PURCHASE TEST")

print(similar_purchases[
    ["transaction_id", "customer_id", "product", "quantity"]
].to_string(index=False))

print("Number of transactions:", len(similar_purchases))
print("Different customers:",
      similar_purchases["customer_id"].nunique())

# QUESTION 4: Is Whole-Wheat Bread declining?

whole_wheat = sales[
    sales["product"] == "Whole-Wheat Bread"
]

week1 = whole_wheat[
    (whole_wheat["date"] >= "2026-12-01") &
    (whole_wheat["date"] <= "2026-12-07")
]

week2 = whole_wheat[
    (whole_wheat["date"] >= "2026-12-08") &
    (whole_wheat["date"] <= "2026-12-14")
]

week1_qty = week1["quantity"].sum()
week2_qty = week2["quantity"].sum()

print("\n4. WHOLE-WHEAT TREND TEST")

print("Week 1 quantity:", week1_qty)
print("Week 2 quantity:", week2_qty)
print("Quantity difference:", week2_qty - week1_qty)

# Verify expected findings

assert event_sales["quantity"].sum() == 120
assert event_sales["net_sales_inr"].sum() == 4800

assert len(missing_report) == 1
assert actual_sales == 4453

assert len(similar_purchases) == 2
assert similar_purchases["customer_id"].nunique() == 2

assert week1_qty == 364
assert week2_qty == 373

print("\n========== ALL SCENARIO TESTS PASSED ==========")