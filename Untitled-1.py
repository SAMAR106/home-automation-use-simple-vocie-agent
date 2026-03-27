from fastapi import FastAPI, APIRouter, HTTPException, UploadFile, File
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Dict, Any, Optional
import uuid
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, roc_curve, roc_auc_score
import joblib
import json
import base64
import io

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['mongodb://localhost:27017']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

app = FastAPI()
api_router = APIRouter(prefix="/api")

MODEL_PATH = ROOT_DIR / "model.pkl"
model = None
feature_names = []
model_metrics = {}

class PredictionInput(BaseModel):
    features: List[float]

class PredictionResponse(BaseModel):
    prediction: int
    probability: List[float]
    diagnosis: str

class TrainResponse(BaseModel):
    message: str
    accuracy: float
    metrics: Dict[str, Any]

class ModelStatus(BaseModel):
    is_trained: bool
    accuracy: Optional[float] = None
    last_trained: Optional[str] = None

class DatasetInfo(BaseModel):
    n_samples: int
    n_features: int
    feature_names: List[str]
    target_names: List[str]
    class_distribution: Dict[str, int]

def load_model_if_exists():
    global model, feature_names, model_metrics
    if MODEL_PATH.exists():
        try:
            data = joblib.load(MODEL_PATH)
            model = data['model']
            feature_names = data['feature_names']
            model_metrics = data['metrics']
            return True
        except Exception as e:
            logging.error(f"Error loading model: {e}")
    return False

load_model_if_exists()

@api_router.get("/")
async def root():
    return {"message": "OncoVision AI - Breast Cancer Classification API"}

@api_router.post("/model/train", response_model=TrainResponse)
async def train_model():
    global model, feature_names, model_metrics
    
    try:
        data = load_breast_cancer()
        X = data.data
        y = data.target
        feature_names = data.feature_names.tolist()
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)[:, 1]
        
        accuracy = float(accuracy_score(y_test, y_pred))
        conf_matrix = confusion_matrix(y_test, y_pred).tolist()
        class_report = classification_report(y_test, y_pred, target_names=data.target_names, output_dict=True)
        
        fpr, tpr, thresholds = roc_curve(y_test, y_pred_proba)
        auc_score = float(roc_auc_score(y_test, y_pred_proba))
        
        feature_importance = model.feature_importances_.tolist()
        
        model_metrics = {
            "accuracy": accuracy,
            "confusion_matrix": conf_matrix,
            "classification_report": class_report,
            "roc_curve": {
                "fpr": fpr.tolist(),
                "tpr": tpr.tolist()
            },
            "auc_score": auc_score,
            "feature_importance": [
                {"feature": name, "importance": float(imp)}
                for name, imp in zip(feature_names, feature_importance)
            ]
        }
        
        joblib.dump({
            'model': model,
            'feature_names': feature_names,
            'metrics': model_metrics
        }, MODEL_PATH)
        
        await db.model_history.insert_one({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "accuracy": accuracy,
            "auc_score": auc_score
        })
        
        return TrainResponse(
            message="Model trained successfully",
            accuracy=accuracy,
            metrics=model_metrics
        )
    
    except Exception as e:
        logging.error(f"Training error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/model/metrics")
async def get_metrics():
    if not model or not model_metrics:
        raise HTTPException(status_code=404, detail="Model not trained yet")
    return model_metrics

@api_router.get("/model/status", response_model=ModelStatus)
async def get_model_status():
    if model:
        last_trained = None
        history = await db.model_history.find_one(
            {}, 
            {"_id": 0},
            sort=[("timestamp", -1)]
        )
        if history:
            last_trained = history.get("timestamp")
        
        return ModelStatus(
            is_trained=True,
            accuracy=model_metrics.get("accuracy"),
            last_trained=last_trained
        )
    return ModelStatus(is_trained=False)

@api_router.post("/model/predict", response_model=PredictionResponse)
async def predict_single(input_data: PredictionInput):
    if not model:
        raise HTTPException(status_code=404, detail="Model not trained yet")
    
    try:
        features = np.array(input_data.features).reshape(1, -1)
        prediction = int(model.predict(features)[0])
        probability = model.predict_proba(features)[0].tolist()
        
        diagnosis = "Benign" if prediction == 1 else "Malignant"
        
        await db.predictions.insert_one({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "features": input_data.features,
            "prediction": prediction,
            "diagnosis": diagnosis,
            "probability": probability
        })
        
        return PredictionResponse(
            prediction=prediction,
            probability=probability,
            diagnosis=diagnosis
        )
    
    except Exception as e:
        logging.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/model/predict-batch")
async def predict_batch(file: UploadFile = File(...)):
    if not model:
        raise HTTPException(status_code=404, detail="Model not trained yet")
    
    try:
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))
        
        if df.shape[1] != 30:
            raise HTTPException(
                status_code=400,
                detail=f"Expected 30 features, got {df.shape[1]}"
            )
        
        predictions = model.predict(df.values)
        probabilities = model.predict_proba(df.values)
        
        results = []
        for i, (pred, prob) in enumerate(zip(predictions, probabilities)):
            results.append({
                "row": i + 1,
                "prediction": int(pred),
                "diagnosis": "Benign" if pred == 1 else "Malignant",
                "probability": prob.tolist()
            })
        
        return {"predictions": results}
    
    except Exception as e:
        logging.error(f"Batch prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/dataset/info", response_model=DatasetInfo)
async def get_dataset_info():
    try:
        data = load_breast_cancer()
        return DatasetInfo(
            n_samples=int(data.data.shape[0]),
            n_features=int(data.data.shape[1]),
            feature_names=data.feature_names.tolist(),
            target_names=data.target_names.tolist(),
            class_distribution={
                data.target_names[0]: int(np.sum(data.target == 0)),
                data.target_names[1]: int(np.sum(data.target == 1))
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()