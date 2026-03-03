from fastapi import FastAPI, Response
from api.schemas import CropFeatures,CropPrediction,BatchCropFeatures
from api.inference import predict_single,predict_batch
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from monitoring.metrics import (
    REQUEST_COUNT,
    REQUEST_LATENCY,
    STRESS_HIGH,
    STRESS_LOW
)
import time

app=FastAPI(
    title="AI-Based Crop Health Monitoring API",
    description="Predicts crop stress using drone multispectral vegetation indices",
    version="1.0.0"
)

@app.get("/")
def health_check():
    return {"status":"API is running"}

@app.post("/predict", response_model=CropPrediction)
def predict_crop_stress(features: CropFeatures):
    start = time.time()

    result = predict_single(features.dict())

    REQUEST_COUNT.inc()
    REQUEST_LATENCY.observe(time.time() - start)

    if result["stress_probability"] >= 0.7:
        STRESS_HIGH.inc()
    else:
        STRESS_LOW.inc()

    return result

@app.get("/metrics")
def metrics():
    return Response(
        generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )

@app.post("/predict-batch")
def predict_crop_stress_batch(features: BatchCropFeatures):
    return {
        "predictions":predict_batch([tile.dict() for tile in batch.tiles])
    }