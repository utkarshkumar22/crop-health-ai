import joblib
from pathlib import Path
from sklearn.preprocessing import StandardScaler

FEATURES = [
    "ndvi_mean", "ndvi_std", "ndvi_min", "ndvi_max",
    "gndvi", "savi", "evi",
    "red_edge_1", "red_edge_2",
    "nir_reflectance", "soil_brightness",
    "canopy_density", "moisture_index",
]

SCALER_PATH = Path(__file__).parent.parent / "models" / "scaler.pkl"


def fit_preprocessor(df):
    X = df[FEATURES]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    joblib.dump(scaler, SCALER_PATH)

    return X_scaled


def transform_features(df):
    X = df[FEATURES]

    scaler = joblib.load(SCALER_PATH)
    X_scaled = scaler.transform(X)

    return X_scaled