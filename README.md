# 🌾 AI-Based Crop Health Monitoring Using Drone Multispectral Data

## 📌 Project Overview

This project implements an **end-to-end AI pipeline** to detect crop stress using **drone-derived multispectral vegetation indices**. The system predicts crop health at a fine-grained spatial level, aggregates predictions across the field, and generates **stress heatmaps** to support data-driven agricultural and drone inspection decisions.

The project is designed as a **production-grade ML system**, covering data validation, model training, deployment, spatial analysis, and monitoring.

---

## 🎯 Problem Statement

Early detection of crop stress is critical for improving yield, reducing water usage, and optimizing fertilizer application. Drone-based multispectral analysis provides rich vegetation indicators, but actionable insights require intelligent aggregation and interpretation.

This project answers:

* Can we accurately classify stressed vs healthy crop regions using multispectral indices?
* Can predictions be aggregated spatially to guide targeted field interventions?
* How can such a model be deployed and monitored reliably in production?

---

## 📊 Dataset Description

The dataset represents **processed multispectral outputs** obtained after drone imagery analysis. Each row corresponds to a spatial tile in an agricultural field.

### Features

| Feature         | Description                                 |
| --------------- | ------------------------------------------- |
| ndvi_mean       | Average vegetation vigor in tile            |
| ndvi_std        | Variability of vegetation health            |
| ndvi_min        | Minimum vegetation index (localized stress) |
| ndvi_max        | Maximum vegetation index                    |
| gndvi           | Sensitive to nitrogen and water stress      |
| savi            | Soil-adjusted vegetation index              |
| evi             | Enhanced vegetation index for dense canopy  |
| red_edge_1      | Early chlorophyll stress indicator          |
| red_edge_2      | Deeper vegetation stress signal             |
| nir_reflectance | Near-infrared reflectance (biomass health)  |
| soil_brightness | Exposed soil indicator                      |
| canopy_density  | Percentage of vegetation cover              |
| moisture_index  | Water availability indicator                |
| grid_x, grid_y  | Spatial grid coordinates                    |

### Target

* `crop_health_label`

  * `0` → Healthy
  * `1` → Stressed

> **Note:** Raw image processing is intentionally excluded. The dataset simulates realistic outputs from a drone perception pipeline.

---

## 🧠 ML Approach

### Model

* **Random Forest Classifier**
* Handles nonlinear interactions between vegetation indices
* Robust to correlated features

### Preprocessing

* Feature scaling using `StandardScaler`
* Spatial features (`grid_x`, `grid_y`) excluded from training

### Evaluation Metrics

* Precision
* Recall *(prioritized for stressed crops)*
* F1-score
* ROC-AUC

> Accuracy alone is insufficient because missing stressed regions can lead to yield loss.

---

## 🗺️ Spatial Analysis & Visualization

Model predictions are aggregated at the grid level to generate a **field-level crop stress heatmap**.

### Spatial Aggregation

* Predictions grouped by `(grid_x, grid_y)`
* Mean stress probability computed per grid cell

### Output

* Heatmaps highlighting:

  * High-stress zones (priority intervention)
  * Medium-stress zones (follow-up inspection)
  * Healthy zones (normal monitoring)

---

## 🚁 Agronomy & Drone Interpretation

**High Stress Areas**

* Low NDVI mean and low moisture index
* Action: Targeted irrigation, soil testing, fertilizer correction

**Medium Stress Areas**

* Red-edge anomalies with moderate NDVI
* Action: Follow-up drone inspection

**Healthy Areas**

* Dense canopy and stable moisture
* Action: Routine monitoring

This enables **precision agriculture**, reducing unnecessary resource usage.

---

## 🚀 Deployment Architecture

```
CSV Input
   ↓
Preprocessing & Validation
   ↓
ML Model (MLflow Tracked)
   ↓
FastAPI Inference Service
   ↓
Spatial Aggregation Engine
   ↓
Stress Heatmap Visualization
   ↓
Monitoring & Drift Detection
```

### Key Technologies

* **ML:** scikit-learn, MLflow
* **API:** FastAPI
* **Deployment:** Docker
* **Monitoring:** Evidently AI, Prometheus (optional)

---

## 📈 Monitoring & Reliability

The system monitors:

* Feature drift (NDVI, moisture index)
* Prediction distribution drift
* Model performance degradation

**Evidently AI** is used for automated drift detection to ensure long-term reliability.

---

## 📁 Repository Structure

```
crop-health-ai/
│
├── data/
│   ├── raw/
│   ├── processed/
│
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_training.ipynb
│   ├── 03_spatial_analysis.ipynb
│
├── src/
│   ├── preprocessing.py
│   ├── train.py
│   ├── evaluate.py
│   ├── spatial.py
│
├── api/
│   ├── main.py
│   ├── schemas.py
│   ├── inference.py
│
├── monitoring/
│   ├── drift.py
│
├── Dockerfile
├── requirements.txt
├── README.md
```

---

## 📦 How to Run

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Train Model

```bash
python src/train.py
```

### 3. Run API

```bash
uvicorn api.main:app --reload
```

### 4. Docker Deployment

```bash
docker build -t crop-health-ai .
docker run -p 8000:8000 crop-health-ai
```

---

## 🧪 Example API Request

```json
{
  "ndvi_mean": 0.62,
  "ndvi_std": 0.05,
  "ndvi_min": 0.41,
  "ndvi_max": 0.75,
  "gndvi": 0.58,
  "savi": 0.49,
  "evi": 0.51,
  "red_edge_1": 0.33,
  "red_edge_2": 0.29,
  "nir_reflectance": 0.67,
  "soil_brightness": 0.21,
  "canopy_density": 0.78,
  "moisture_index": 0.54
}
```

---

## 🔮 Limitations & Future Work

* Dataset lacks temporal information
* No raw image processing included
* Future improvements:

  * Time-series stress tracking
  * Integration with real drone imagery
  * Multi-crop generalization
  * Automated retraining pipelines

---

## 📌 Resume Highlight

> Built an end-to-end AI system for crop stress detection using drone multispectral indices, featuring MLflow-tracked models, FastAPI deployment, spatial heatmaps, and drift monitoring for precision agriculture.

---

## 👨‍💻 Author

**Utkarsh Kumar**
Full Stack & AI/ML Engineer