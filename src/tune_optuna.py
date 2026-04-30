import optuna
import pandas as pd
import joblib
import os
from sklearn.metrics import f1_score
from xgboost import XGBClassifier
from sklearn.pipeline import Pipeline
from sklearn.calibration import CalibratedClassifierCV
from sklearn.model_selection import train_test_split
from pipeline import pre

def tune_and_calibrate():
    print("Tuning XGBoost with Optuna...")
    df = pd.read_parquet("data/students.parquet")
    X = df.drop(columns=["final_score", "final_grade_band", "passed"])
    y = df["passed"]
    
    Xtr, Xva, ytr, yva = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

    def objective(trial):
        params = dict(
            n_estimators=trial.suggest_int("n_estimators", 100, 300),
            max_depth=trial.suggest_int("max_depth", 3, 7),
            learning_rate=trial.suggest_float("lr", 0.01, 0.2, log=True),
            subsample=trial.suggest_float("subsample", 0.6, 1.0),
            colsample_bytree=trial.suggest_float("colsample_bytree", 0.6, 1.0),
            random_state=42, 
            n_jobs=-1
        )
        xgb = Pipeline([("pre", pre), ("clf", XGBClassifier(**params))])
        xgb.fit(Xtr, ytr)
        p = xgb.predict(Xva)
        return f1_score(yva, p)

    optuna.logging.set_verbosity(optuna.logging.WARNING)
    study = optuna.create_study(direction="maximize")
    study.optimize(objective, n_trials=10)
    
    print("\nBest params:", study.best_params)
    
    # Train final and calibrate
    print("\nTraining final model and calibrating probabilities...")
    best_params = study.best_params
    best_params["learning_rate"] = best_params.pop("lr")
    best_params["random_state"] = 42
    best_params["n_jobs"] = -1
    
    final_pipe = Pipeline([("pre", pre), ("clf", XGBClassifier(**best_params))])
    cal = CalibratedClassifierCV(final_pipe, method="isotonic", cv=3)
    cal.fit(Xtr, ytr)
    
    # Save model
    os.makedirs("models", exist_ok=True)
    joblib.dump(cal, "models/student_perf_calibrated.joblib")
    
    # Save split data for evaluation script
    Xva.to_parquet("data/X_val.parquet")
    pd.DataFrame(yva).to_parquet("data/y_val.parquet")
    
    print("Model saved to models/student_perf_calibrated.joblib")

if __name__ == "__main__":
    tune_and_calibrate()
