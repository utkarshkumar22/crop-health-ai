import joblib
import numpy as np
import pandas as pd
import sys
from pathlib import Path

# Add project root to path for imports
BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.preprocessing import FEATURES,transform_features
MODEL_PATH = BASE_DIR / "models" / "rfc_model.pkl"
ENCODER_PATH = BASE_DIR / "models" / "label_encoder.pkl"

model=joblib.load(MODEL_PATH)
label_encoder=joblib.load(ENCODER_PATH)

def predict_single(features_dict):
    df=pd.DataFrame([features_dict])
    X_scaled=transform_features(df)
    prob=model.predict_proba(X_scaled)[0,1]
    label_num=int(prob>=0.5)
    label=label_encoder.inverse_transform([label_num])[0]
    return {
        "stress_probability":float(prob),
        "stress_label":label
    }

def predict_batch(features_list):
    df=pd.DataFrame(features_list)
    X_scaled=transform_features(df)
    probs=model.predict_proba(X_scaled)[:,1]
    labels_num=(probs>=0.5).astype(int)
    labels=label_encoder.inverse_transform(labels_num)

    results=[]
    for p,l in zip(probs,labels):
        results.append({
            "stress_probability":float(p),
            "stress_label":l
        })
    return results