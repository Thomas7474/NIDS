import os
import pandas as pd
import numpy as np

# -----------------------------
# Paths
# -----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "processed",
    "merged_dataset.csv"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "processed",
    "cleaned_dataset.csv"
)

print("="*60)
print("Loading merged dataset...")
print("="*60)

df = pd.read_csv(DATASET_PATH)

print("Dataset loaded successfully.")




print("\nDataset Shape")
print(df.shape)

print("\nData Types")
print(df.dtypes)

print("\nMemory Usage")

memory = df.memory_usage(deep=True).sum() / 1024**2

print(f"{memory:.2f} MB")


df.columns = df.columns.str.strip()

print("\nColumns cleaned.")


print("\nMissing Values")

missing = df.isnull().sum()

print(missing[missing > 0])


df.replace(
    [np.inf, -np.inf],
    np.nan,
    inplace=True
)

print("\nInfinity values replaced.")



before = len(df)       # Remove missing rows

df.dropna(inplace=True)

after = len(df)

print(f"\nRemoved {before-after} rows containing NaN values.")


before = len(df)    # Remove dup rows
 
df.drop_duplicates(inplace=True)

after = len(df)

print(f"Removed {before-after} duplicate rows.")



print("\nAttack Distribution")

print(df["Label"].value_counts())



df.to_csv(
    OUTPUT_PATH,
    index=False
)

print("\nClean dataset saved successfully.")

print(OUTPUT_PATH)