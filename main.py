"""FastAPI service for the Mental Health Score student project."""

from pathlib import Path
from typing import Literal
import logging

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field


ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "Mental_Health_Model.pkl"
TOP_COUNTRIES = [
    "Other", "India", "USA", "Canada", "Australia", "UK", "Germany",
    "Mexico", "Turkey", "France",
]

app = FastAPI(title="Mental Health Score", version="1.0.0")
logger = logging.getLogger(__name__)
MODEL_LOAD_ERROR = None
try:
    model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None
    if model is None:
        MODEL_LOAD_ERROR = f"Model file not found: {MODEL_PATH.name}"
except Exception as exc:
    model = None
    MODEL_LOAD_ERROR = str(exc)
    logger.exception("Could not load the prediction model")


class StudentScore(BaseModel):
    age: int = Field(ge=10, le=100)
    gender: Literal["Male", "Female"]
    country: str = Field(min_length=1, max_length=80)
    academic_level: Literal["High School", "Undergraduate", "Graduate"]
    most_used_platform: Literal[
        "Facebook", "LinkedIn", "Instagram", "Snapchat", "Twitter", "YouTube",
        "TikTok", "LINE", "KakaoTalk", "VKontakte", "WhatsApp", "WeChat",
    ]
    purpose_of_use: Literal["Networking", "Education", "Entertainment", "News"]
    avg_daily_usage_hours: float = Field(ge=0, le=24)
    daily_unlocks: int = Field(ge=0, le=2000)
    study_hours: float = Field(ge=0, le=24)
    physical_activity_hours: float = Field(ge=0, le=24)
    sleep_hours_per_night: float = Field(ge=0, le=24)
    stress_level: Literal["Low", "Medium", "High", "Very High"]


@app.get("/api/health")
def health():
    return {
        "status": "ok" if model is not None else "model_unavailable",
        "model_loaded": model is not None,
    }


@app.post("/predict")
def predict(data: StudentScore):
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Prediction model is unavailable. Check the server console and confirm Mental_Health_Model.pkl exists.",
        )

    country = data.country.strip()
    row = pd.DataFrame([{
        "Study_Hours": data.study_hours,
        "Age": data.age,
        "Avg_Daily_Usage_Hours": data.avg_daily_usage_hours,
        "Daily_Unlocks": data.daily_unlocks,
        "Physical_Activity_Hours": data.physical_activity_hours,
        "Sleep_Hours_Per_Night": data.sleep_hours_per_night,
        "Stress_Level": data.stress_level,
        "Gender": data.gender,
        "Academic_Level": data.academic_level,
        "Most_Used_Platform": data.most_used_platform,
        "Purpose_Of_Use": data.purpose_of_use,
        "Grouped_country": country if country in TOP_COUNTRIES else "Other",
    }])
    score = float(model.predict(row)[0])
    return {"predicted_mental_health_score": round(max(0.0, min(10.0, score)), 2)}


@app.get("/")
def home():
    return FileResponse(ROOT / "index.html")


ASSETS = {
    "style.css": ROOT / "style.css",
    "script.js": ROOT / "script.js",
}


@app.get("/assets/{asset_name}")
def serve_asset(asset_name: str):
    asset_path = ASSETS.get(asset_name)
    if asset_path is None:
        raise HTTPException(status_code=404, detail="Asset not found")
    return FileResponse(asset_path)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
