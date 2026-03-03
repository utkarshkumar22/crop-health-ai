import os
import pandas as pd
import joblib
import mlflow
import mlflow.sklearn
from pathlib import Path

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from preprocessing import fit_preprocessor
from evaluate import evaluate_classification,print_evaluation

# Use absolute paths based on the file location
BASE_DIR = Path(__file__).parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "crop_health.csv"
MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "rfc_model.pkl"
ENCODER_PATH = MODEL_DIR / "label_encoder.pkl"

MLFLOW_EXPERIMENT="Crop-Health-Monitoring"

def main():
    os.makedirs(MODEL_DIR,exist_ok=True)

    df=pd.read_csv(DATA_PATH)

    label_encoder=LabelEncoder()
    df["crop_health_label_encoded"]=label_encoder.fit_transform(
        df["crop_health_label"]
    )

    joblib.dump(label_encoder,ENCODER_PATH)

    y=df["crop_health_label_encoded"]

    X_scaled=fit_preprocessor(df)

    X_train,X_test,y_train,y_test=train_test_split(
        X_scaled,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model=RandomForestClassifier(
        n_estimators=300,
        max_depth=12,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )

    mlflow.set_experiment(MLFLOW_EXPERIMENT)

    with mlflow.start_run():
        model.fit(X_train,y_train)

        metrics=evaluate_classification(model,X_test,y_test)
        print_evaluation(metrics)

        mlflow.log_metric(
            "roc_auc",
            metrics["roc_auc"]
        )
        mlflow.log_metric(
            "recall_stressed",
            metrics["classification_report"]["1"]["recall"]
        )
        mlflow.log_metric(
            "precision_stressed",
            metrics["classification_report"]["1"]["precision"]
        )

        mlflow.sklearn.log_model(model,"model")

        joblib.dump(model,MODEL_PATH)

if __name__=="__main__":
    main()
