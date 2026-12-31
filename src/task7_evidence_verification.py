import pandas as pd
from pathlib import Path

# Project folder location
project_folder = Path(__file__).resolve().parent.parent

print("=" * 55)
print("RETAILBRAIN AI - L0 TASK 7 EVIDENCE VERIFICATION")
print("=" * 55)

# Required project files
required_files = [
    "README.md",
    "requirements.txt",
    "data/raw_sales_transactions.csv",
    "data/daily_report_status.csv",
    "data/investigation_cases.csv",
    "data/cleaned/clean_sales_transactions.csv",
    "reports/L0_business_insights.md",
    "reports/L0_Task7_Evidence_Checklist.md",
    "src/independent_sales_verification.py",
    "src/owner_question_scenario_tests.py"
]

print("\n1. PROJECT FILE CHECK")

missing_files = []

for file_name in required_files:
    file_path = project_folder / file_name

    if file_path.exists():
        print("[FOUND]", file_name)
    else:
        print("[MISSING]", file_name)
        missing_files.append(file_name)

# Load cleaned dataset
cleaned_file = (
    project_folder / "data" / "cleaned"
    / "clean_sales_transactions.csv"
)

print("\n2. CLEANED DATASET CHECK")

if cleaned_file.exists():

    sales = pd.read_csv(cleaned_file)

    print("Total records:", len(sales))
    print("Total transaction IDs:", sales["transaction_id"].nunique())
    print("Total sales:", sales["net_sales_inr"].sum())
    print("Total quantity:", sales["quantity"].sum())

    # Verify expected values
    sales_check = sales["net_sales_inr"].sum() == 140974
    quantity_check = sales["quantity"].sum() == 3801
    records_check = len(sales) == 1176
    unique_check = (
        sales["transaction_id"].nunique() == 1176
    )

    print("\n3. DATA VERIFICATION RESULTS")

    print("Sales verification:", "PASSED" if sales_check else "FAILED")
    print("Quantity verification:", "PASSED" if quantity_check else "FAILED")
    print("Record count verification:", "PASSED" if records_check else "FAILED")
    print("Transaction uniqueness:", "PASSED" if unique_check else "FAILED")

else:
    sales_check = False
    quantity_check = False
    records_check = False
    unique_check = False

    print("Cleaned dataset not found.")

# Screenshot folder check
print("\n4. EVIDENCE SCREENSHOT CHECK")

evidence_folder = project_folder / "evidence"

expected_screenshots = [
    "01_data_inspection.png",
    "02_data_cleaning.png",
    "03_report_reconciliation.png",
    "04_sales_verification.png",
    "05_owner_scenario_tests.png"
]

if evidence_folder.exists():

    missing_screenshots = []

    for screenshot in expected_screenshots:
        if (evidence_folder / screenshot).exists():
            print("[FOUND]", screenshot)
        else:
            print("[PENDING]", screenshot)
            missing_screenshots.append(screenshot)

else:
    missing_screenshots = expected_screenshots
    print("Evidence folder not created yet.")

# Final status
print("\n5. FINAL TASK 7 CHECK")

if (
    len(missing_files) == 0
    and sales_check
    and quantity_check
    and records_check
    and unique_check
    and len(missing_screenshots) == 0
):
    print("PROJECT FILES: PASSED")
    print("DATA VERIFICATION: PASSED")
    print("SCREENSHOT CHECK: PASSED")
    print("\nTASK 7 LOCAL EVIDENCE CHECK: PASSED")

else:
    print("PROJECT FILES:", "PASSED" if len(missing_files) == 0 else "PENDING")
    print("DATA VERIFICATION:",
          "PASSED" if all([
              sales_check,
              quantity_check,
              records_check,
              unique_check
          ]) else "FAILED")
    print("SCREENSHOT CHECK:",
          "PASSED" if len(missing_screenshots) == 0 else "PENDING")

    print("\nPlease complete the pending items.")



print("\n" + "=" * 55)
print("TASK 7 CHECK FINISHED")
print("=" * 55)