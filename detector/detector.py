import os
import joblib
import pandas as pd

# ==========================================================
# Paths
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_DIR = os.path.join(BASE_DIR, "model")

# ==========================================================
# Load Model
# ==========================================================

model = joblib.load(
    os.path.join(MODEL_DIR, "random_forest.pkl")
)

print("Random Forest Model Loaded Successfully!")

# ==========================================================
# Load Training Feature Names
# ==========================================================

feature_columns = joblib.load(
    os.path.join(MODEL_DIR, "feature_columns.pkl")
)

print("Feature Columns Loaded!")

# ==========================================================
# Predict Function
# ==========================================================

def predict_attack(flow_features):
    """
    Predict attack type from extracted flow features.
    """

    data = {}

    # Fill all expected columns
    for column in feature_columns:
        data[column] = flow_features.get(column, 0)

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]

    return prediction