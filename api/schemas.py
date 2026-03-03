from pydantic import BaseModel
from typing import List

class CropFeatures(BaseModel):
    ndvi_mean:float
    ndvi_std:float
    ndvi_min:float
    ndvi_max:float
    gndvi:float
    savi:float
    evi:float
    red_edge_1:float
    red_edge_2:float
    nir_reflectance:float
    soil_brightness:float
    canopy_density:float
    moisture_index:float

class CropPrediction(BaseModel):
    stress_probability:float
    stress_label:str

class BatchCropFeatures(BaseModel):
    tiles:List[CropFeatures]