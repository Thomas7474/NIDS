import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier


from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET = os.path.join(
    BASE_DIR,
    "dataset",
    "processed",
    "cleaned_dataset.csv"
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "model"
)

os.makedirs(MODEL_DIR, exist_ok=True)


print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = pd.read_csv(DATASET)

print(df.shape)

print("Columns after loading:")
print(df.columns.tolist())



print("\nCreating representative sample...")

# ==========================================================
# Training Configuration
# ==========================================================

SAMPLE_SIZE = 500000
TEST_SIZE = 0.2
RANDOM_STATE = 42

# ==========================================================
# Create Representative Sample
# ==========================================================

print("\nCreating Representative Sample...")

SAMPLE_SIZE = 500000

if len(df) > SAMPLE_SIZE:
    df = df.sample(
        n=SAMPLE_SIZE,
        random_state=42
    ).reset_index(drop=True)

print("Sample Shape:", df.shape)
print(df.columns)

print(df.columns.tolist())

# ==========================================================
# Split Features and Labels
# ==========================================================

print("\n" + "=" * 60)
print("Separating Features and Labels")
print("=" * 60)

X = df.drop(columns=["Label"])

print("Saving feature columns...")

joblib.dump(
    X.columns.tolist(),
    os.path.join(MODEL_DIR, "feature_columns.pkl")
)

y = df["Label"]

print("Feature columns saved.")
print("Number of features:", len(X.columns))

print("Feature Matrix Shape :", X.shape)
print("Label Vector Shape   :", y.shape)

# ==========================================================
# Label Encoding
# ==========================================================

print("\n" + "=" * 60)
print("Encoding Labels")
print("=" * 60)

encoder = LabelEncoder()

y = encoder.fit_transform(y)

print("Number of Classes:", len(encoder.classes_))
print("Classes:", encoder.classes_)


# ==========================================================
# Train Test Split
# ==========================================================

print("\n" + "=" * 60)
print("Splitting Dataset")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE,
    stratify=y
)

print("Training Set :", X_train.shape)
print("Testing Set  :", X_test.shape)

# ==========================================================
# Feature Scaling
# ==========================================================

print("\n" + "=" * 60)
print("Scaling Features")
print("=" * 60)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

print("Scaling Completed.")


# ==========================================================
# Save Scaler and Label Encoder
# ==========================================================

joblib.dump(
    scaler,
    os.path.join(MODEL_DIR, "scaler.pkl")
)

joblib.dump(
    encoder,
    os.path.join(MODEL_DIR, "label_encoder.pkl")
)

print("\nScaler and Label Encoder saved successfully.")


# ==========================================================
# Logistic Regression
# ==========================================================

print("\n" + "=" * 60)
print("Training Logistic Regression")
print("=" * 60)

model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

model.fit(X_train, y_train)

print("Training Completed.")

print("\nMaking Predictions...")

y_pred = model.predict(X_test)

print("Prediction Completed.")

print("\nEvaluating Logistic Regression Model...")

accuracy = accuracy_score(y_test, y_pred)

print(f"\nAccuracy : {accuracy:.4f}")

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=encoder.classes_
))

print("\nConfusion Matrix:")
cm = confusion_matrix(y_test, y_pred)
print(cm)

# ==========================================================
# Decision Tree
# ==========================================================

print("\n" + "=" * 60)
print("Training Decision Tree")
print("=" * 60)

tree = DecisionTreeClassifier(
    random_state=42
)

tree.fit(X_train, y_train)

print("Training Completed.")

tree_pred = tree.predict(X_test)

tree_accuracy = accuracy_score(
    y_test,
    tree_pred
)

print(f"Decision Tree Accuracy : {tree_accuracy:.4f}")

# ==========================================================
# Random Forest
# ==========================================================

print("\n" + "=" * 60)
print("Training Random Forest")
print("=" * 60)

forest = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

forest.fit(X_train, y_train)

print("Training Completed.")

forest_pred = forest.predict(X_test)

forest_accuracy = accuracy_score(
    y_test,
    forest_pred
)

print(f"Random Forest Accuracy : {forest_accuracy:.4f}")

# ==========================================================
# Model Comparison
# ==========================================================

print("\n" + "=" * 60)
print("Model Comparison")
print("=" * 60)

print(f"Logistic Regression Accuracy : {accuracy:.4f}")
print(f"Decision Tree Accuracy       : {tree_accuracy:.4f}")
print(f"Random Forest Accuracy       : {forest_accuracy:.4f}")


print("\nClassification Report (Random Forest)")          #classification report
print(classification_report(
    y_test,
    forest_pred,
    target_names=encoder.classes_
))


print("\nConfusion Matrix (Random Forest)")             #Confusion Matrix
print(confusion_matrix(
    y_test,
    forest_pred
))


joblib.dump(
    forest,
    os.path.join(MODEL_DIR, "random_forest.pkl")
)

print("\nRandom Forest model saved successfully.")