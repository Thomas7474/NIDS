import joblib

cols = joblib.load("model/feature_columns.pkl")

print("Total Features:", len(cols))
print()

for i, col in enumerate(cols, start=1):
    print(f"{i}. {col}")