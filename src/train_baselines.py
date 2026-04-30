import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from pipeline import pre

def train_baselines():
    print("Training Baselines...")
    df = pd.read_parquet("data/students.parquet")
    
    # Exclude leakage features and target
    X = df.drop(columns=["final_score", "final_grade_band", "passed"])
    y = df["passed"]
    
    logit = Pipeline([
        ("pre", pre),
        ("clf", LogisticRegression(max_iter=500, random_state=42))
    ])
    
    rf = Pipeline([
        ("pre", pre),
        ("clf", RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1))
    ])
    
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    
    for name, model in [("LogReg", logit), ("RandomForest", rf)]:
        print(f"Evaluating {name}...")
        scores = cross_val_score(model, X, y, cv=cv, scoring="f1", n_jobs=-1)
        print(f"{name} F1 Score: {scores.mean():.4f} +/- {scores.std():.4f}")

if __name__ == "__main__":
    train_baselines()
