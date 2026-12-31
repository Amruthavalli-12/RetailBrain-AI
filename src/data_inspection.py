
import pandas as pd
from pathlib import Path

# Get the project folder location
project_folder = Path(__file__).resolve().parent.parent

# Read the sales dataset
file_path = project_folder / "data" / "raw_sales_transactions.csv"

df = pd.read_csv(file_path)

# Display the dataset
print("SALES DATASET")
print(df)

# Display number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# Display first 5 records
print("\nFirst 5 Records:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate transaction IDs
print("\nDuplicate Transaction IDs:")
print(df[df.duplicated(subset=["transaction_id"], keep=False)])


# Check unique transaction IDs
print("\nUnique Transaction IDs:")
print(df["transaction_id"].nunique())

# Check unique products
print("\nProducts Available:")
print(df["product"].unique())

# Check store names
print("\nStore Names:")
print(df["store_name"].unique())

# Count records by store
print("\nRecords Per Store:")
print(df["store_name"].value_counts())

# Count records by product
print("\nRecords Per Product:")
print(df["product"].value_counts())

# Check duplicate record IDs
print("\nDuplicate Record IDs:")
print(df["record_id"].duplicated().sum())
