import os
import pandas as pd

# ==========================================================
# Paths
# ==========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_PATH = os.path.join(BASE_DIR, "dataset", "raw")
PROCESSED_PATH = os.path.join(BASE_DIR, "dataset", "processed")

# Create processed folder if it doesn't exist
os.makedirs(PROCESSED_PATH, exist_ok=True)

# ==========================================================
# Find all CSV files
# ==========================================================

csv_files = [
    file for file in os.listdir(RAW_PATH)
    if file.endswith(".csv")
]

print("=" * 60)
print(f"Found {len(csv_files)} CSV files:\n")

for file in csv_files:
    print(file)

# ==========================================================
# Load and Merge Datasets
# ==========================================================

print("\n" + "=" * 60)
print("Loading datasets...\n")

dfs = []

for file in csv_files:

    path = os.path.join(RAW_PATH, file)

    print(f"Reading: {file}")

    df = pd.read_csv(path)

    dfs.append(df)

merged_df = pd.concat(dfs, ignore_index=True)

print("\nDatasets merged successfully!")

# ==========================================================
# Dataset Information
# ==========================================================

print("\n" + "=" * 60)
print("Dataset Shape")
print("=" * 60)

print(merged_df.shape)

print("\n" + "=" * 60)
print("Columns")
print("=" * 60)

print(merged_df.columns.tolist())

# ==========================================================
# Missing Values
# ==========================================================

print("\n" + "=" * 60)
print("Missing Values")
print("=" * 60)

print(merged_df.isnull().sum())

# ==========================================================
# Duplicate Rows
# ==========================================================

duplicates = merged_df.duplicated().sum()

print("\n" + "=" * 60)
print("Duplicate Rows")
print("=" * 60)

print(duplicates)

# ==========================================================
# Attack Distribution
# ==========================================================

print("\n" + "=" * 60)
print("Attack Labels")
print("=" * 60)

print(merged_df[" Label"].value_counts())

# ==========================================================
# Save Merged Dataset
# ==========================================================

merged_file = os.path.join(PROCESSED_PATH, "merged_dataset.csv")

print("\n" + "=" * 60)
print("Saving merged dataset...")
print("=" * 60)

merged_df.to_csv(merged_file, index=False)

print("\nMerged dataset saved successfully!")
print(f"Location: {merged_file}")

print("\n" + "=" * 60)
print("Preprocessing Step 1 Completed Successfully!")
print("=" * 60)