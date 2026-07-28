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

try:
    model = joblib.load(os.path.join(MODEL_DIR, "random_forest.pkl"))
    print("random_forest.pkl loaded")
except Exception as e:
    print("random_forest.pkl:", e)

try:
    scaler = joblib.load(os.path.join(MODEL_DIR, "scaler.pkl"))
    print("scaler.pkl loaded")
except Exception as e:
    print("scaler.pkl:", e)

try:
    label_encoder = joblib.load(os.path.join(MODEL_DIR, "label_encoder.pkl"))
    print("label_encoder.pkl loaded")
except Exception as e:
    print("label_encoder.pkl:", e)

try:
    feature_columns = joblib.load(os.path.join(MODEL_DIR, "feature_columns.pkl"))
    print("feature_columns.pkl loaded")
except Exception as e:
    print("feature_columns.pkl:", e)
    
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