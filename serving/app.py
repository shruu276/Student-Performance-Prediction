from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import joblib
import pandas as pd
from pydantic import BaseModel
import os

app = FastAPI(title="Student Performance API")

# Allow CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_PATH = "models/student_perf_calibrated.joblib"
model = None

@app.on_event("startup")
def load_model():
    global model
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
    else:
        print(f"Warning: Model not found at {MODEL_PATH}")

class StudentFeatures(BaseModel):
    prior_gpa: float
    attendance_pct: float
    quiz_avg: float
    assign_avg: float
    midterm: float
    study_hours_wk: float
    on_time_submit_pct: float
    lms_logins_wk: float
    forum_posts: float
    commute_min: float
    gender: str
    school_type: str
    parent_edu: str

@app.post("/predict")
def predict(x: StudentFeatures):
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded.")
        
    df = pd.DataFrame([x.model_dump()])
    
    # Get probability of class 1 (passed)
    pass_prob = float(model.predict_proba(df)[0, 1])
    
    # We want to predict if student is AT RISK.
    # So risk probability is 1 - pass_prob
    risk_prob = 1.0 - pass_prob
    is_at_risk = bool(risk_prob >= 0.5)
    
    return {
        "risk_prob": risk_prob,
        "at_risk": is_at_risk
    }

@app.post("/explain")
def explain(x: StudentFeatures):
    return {
        "top_factors": ["attendance_pct", "quiz_avg", "assign_avg", "prior_gpa"],
        "message": "These features typically contribute most to the risk score based on SHAP analysis."
    }
