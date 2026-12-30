# Mental Health Score

A FastAPI and frontend-based student wellness analytics project that predicts a mental health score from academic habits, lifestyle, social media usage, and stress level.

## Features

- Student profile and lifestyle input form
- Predicted mental health score from 0 to 10
- Visual gauge for the prediction result
- FastAPI prediction endpoint
- Health check endpoint
- Informational wellness disclaimer

## Project Files

- `index.html` - Web interface
- `style.css` - Page styling
- `script.js` - Form and prediction handling
- `main.py` - FastAPI application
- `Mental_Health_Model.pkl` - Trained prediction model
- `Student Social Media And Mental Health Impact.csv` - Source dataset
- `ML_Project.ipynb` - Model development notebook
- `requirements.txt` - Python dependencies

## Setup

Python 3.10 or newer is recommended.

```powershell
cd "C:\Users\rumy\Desktop\Machine Learning"
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the Application

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000 in a browser.

## API Endpoints

### Health check

```text
GET /api/health
```

### Prediction

```text
POST /predict
```

Example request body:

```json
{
  "age": 21,
  "gender": "Male",
  "country": "India",
  "academic_level": "Graduate",
  "most_used_platform": "Instagram",
  "purpose_of_use": "Education",
  "avg_daily_usage_hours": 5,
  "daily_unlocks": 60,
  "study_hours": 2,
  "physical_activity_hours": 1,
  "sleep_hours_per_night": 7,
  "stress_level": "Medium"
}
```

Example response:

```json
{
  "predicted_mental_health_score": 6.26
}
```

## Disclaimer

This project is for educational and informational purposes only. It does not provide a medical diagnosis or professional mental health assessment.
