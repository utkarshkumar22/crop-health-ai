import pandas as pd

HIGH_STRESS_THRESHOLD=0.7
MEDIUM_STRESS_THRESHOLD=0.4

def attach_predictions(df,stress_probabilities):
    df_out=df.copy()
    df_out["stress_probability"]=stress_probabilities

    return df_out

def aggregate_by_grid(df):
    grid_risk=(
        df.groupby(["grid_x","grid_y"])
        ["stress_probability"]
        .mean()
        .reset_index()
    )

    return grid_risk

def classify_stress_level(probability):
    if probability>=HIGH_STRESS_THRESHOLD:
        return "High Stress"
    elif probability>=MEDIUM_STRESS_THRESHOLD:
        return "Medium Stress"
    else:
        return "Low Stress"

def assign_stress_levels(grid_risk_df):
    df_out=grid_risk_df.copy()
    df_out["stress_level"]=df_out["stress_probability"].apply(
        classify_stress_level
    )
    return df_out