import os
import joblib
import pandas as pd

# ==========================================================
# Project Paths
# ==========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_DIR = os.path.join(BASE_DIR, "model")

# ==========================================================
# Load Saved Objects
# ==========================================================

model = joblib.load(
    os.path.join(MODEL_DIR, "random_forest.pkl")
)

scaler = joblib.load(
    os.path.join(MODEL_DIR, "scaler.pkl")
)

label_encoder = joblib.load(
    os.path.join(MODEL_DIR, "label_encoder.pkl")
)

feature_columns = joblib.load(
    os.path.join(MODEL_DIR, "feature_columns.pkl")
)

print("Prediction model loaded successfully.")

# ==========================================================
# Prediction Function
# ==========================================================

def predict_attack(features):
    """
    Predict attack type from extracted packet/flow features.

    Parameters
    ----------
    features : dict

    Returns
    -------
    prediction : str
    confidence : float
    """

    # ---------------------------------------------
    # Create one-row dataframe
    # ---------------------------------------------

    sample = {}

    for column in feature_columns:
        sample[column] = 0

    # ---------------------------------------------
    # Fill available values
    # ---------------------------------------------

    for key, value in features.items():

        if key in sample:
            sample[key] = value

    df = pd.DataFrame([sample])

    # ---------------------------------------------
    # Scale Features
    # ---------------------------------------------

    scaled = scaler.transform(df)

    # ---------------------------------------------
    # Prediction
    # ---------------------------------------------

    prediction = model.predict(scaled)[0]

    confidence = model.predict_proba(scaled).max()

    label = label_encoder.inverse_transform([prediction])[0]

    return label, float(confidence)