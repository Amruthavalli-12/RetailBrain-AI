
import pandas as pd
from pathlib import Path

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Read original dataset
input_file = project_folder / "data" / "raw_sales_transactions.csv"

df = pd.read_csv(input_file)

print("ORIGINAL DATASET")
print("Total records:", len(df))

# Identify duplicate transaction records
duplicates = df[
    df.duplicated(subset=["transaction_id"], keep=False)
]

print("\nDuplicate transaction records:")
print(duplicates[
    ["record_id", "transaction_id", "customer_id",
     "product", "quantity", "record_status"]
])

# Remove only records explicitly marked as duplicate uploads
clean_df = df[
    df["record_status"] != "Duplicate Upload"
].copy()

print("\nCLEANED DATASET")
print("Records before cleaning:", len(df))
print("Records after cleaning:", len(clean_df))
print("Records removed:", len(df) - len(clean_df))

# Verify transaction IDs are now unique
if clean_df["transaction_id"].duplicated().any():
    print("\nWarning: Other duplicate transaction IDs remain.")
else:
    print("\nAll transaction IDs are unique.")

    # Create cleaned folder if it does not exist
    output_folder = project_folder / "data" / "cleaned"
    output_folder.mkdir(parents=True, exist_ok=True)

    # Save cleaned dataset
    output_file = output_folder / "clean_sales_transactions.csv"

    clean_df.to_csv(output_file, index=False)

    print("\nCleaned dataset saved successfully!")
    print("File location:", output_file)
