import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# ==========================================================
# Paths
# ==========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET = os.path.join(
    BASE_DIR,
    "dataset",
    "processed",
    "cleaned_dataset.csv"
)

MODEL_DIR = os.path.join(BASE_DIR, "model")

REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

# ==========================================================
# Load Dataset
# ==========================================================

print("=" * 60)
print("Loading Dataset")
print("=" * 60)

df = pd.read_csv(DATASET)

print(df.shape)

# ==========================================================
# Representative Sample
# ==========================================================

SAMPLE_SIZE = 500000

if len(df) > SAMPLE_SIZE:
    df = df.sample(
        n=SAMPLE_SIZE,
        random_state=42
    ).reset_index(drop=True)

print("Sample Shape:", df.shape)

# ==========================================================
# Features & Labels
# ==========================================================

X = df.drop(columns=["Label"])
y = df["Label"]

encoder = LabelEncoder()
y = encoder.fit_transform(y)

# ==========================================================
# Train/Test Split
# ==========================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# ==========================================================
# Load Scaler
# ==========================================================

scaler = joblib.load(
    os.path.join(MODEL_DIR, "scaler.pkl")
)

X_test_scaled = scaler.transform(X_test)

# ==========================================================
# Load Model
# ==========================================================

model = joblib.load(
    os.path.join(MODEL_DIR, "random_forest.pkl")
)

# ==========================================================
# Prediction
# ==========================================================

y_pred = model.predict(X_test_scaled)

# ==========================================================
# Accuracy
# ==========================================================

accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy :", accuracy)

# ==========================================================
# Classification Report
# ==========================================================

report = classification_report(
    y_test,
    y_pred,
    target_names=encoder.classes_,
    zero_division=0
)

print(report)

with open(
    os.path.join(REPORT_DIR, "classification_report.txt"),
    "w",
    encoding="utf-8"
) as f:
    f.write(report)

# ==========================================================
# Confusion Matrix
# ==========================================================

cm = confusion_matrix(y_test, y_pred)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=encoder.classes_
)

fig, ax = plt.subplots(figsize=(12, 12))

disp.plot(
    cmap="Blues",
    ax=ax,
    xticks_rotation=90
)

plt.tight_layout()

plt.savefig(
    os.path.join(
        REPORT_DIR,
        "confusion_matrix.png"
    ),
    dpi=300
)

plt.close()

# ==========================================================
# Feature Importance
# ==========================================================

importance = model.feature_importances_

feature_df = pd.DataFrame({
    "Feature": X.columns,
    "Importance": importance
})

feature_df = feature_df.sort_values(
    by="Importance",
    ascending=False
)

feature_df.to_csv(
    os.path.join(
        REPORT_DIR,
        "feature_importance.csv"
    ),
    index=False
)

# ==========================================================
# Plot Top 20 Features
# ==========================================================

top20 = feature_df.head(20)

plt.figure(figsize=(10, 8))

plt.barh(
    top20["Feature"],
    top20["Importance"]
)

plt.gca().invert_yaxis()

plt.title("Top 20 Feature Importances")

plt.xlabel("Importance")

plt.tight_layout()

plt.savefig(
    os.path.join(
        REPORT_DIR,
        "feature_importance.png"
    ),
    dpi=300
)

plt.close()

print("\nReports saved successfully!")

print(f"Classification Report : {os.path.join(REPORT_DIR, 'classification_report.txt')}")
print(f"Confusion Matrix      : {os.path.join(REPORT_DIR, 'confusion_matrix.png')}")
print(f"Feature Importance    : {os.path.join(REPORT_DIR, 'feature_importance.png')}")
print(f"Feature CSV           : {os.path.join(REPORT_DIR, 'feature_importance.csv')}")