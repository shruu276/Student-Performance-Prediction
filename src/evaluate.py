import pandas as pd
import numpy as np
import joblib
from sklearn.metrics import classification_report, roc_auc_score, brier_score_loss, confusion_matrix

def evaluate_model():
    print("Evaluating Calibrated Model...")
    
    try:
        cal = joblib.load("models/student_perf_calibrated.joblib")
        Xva = pd.read_parquet("data/X_val.parquet")
        yva = pd.read_parquet("data/y_val.parquet")["passed"]
    except FileNotFoundError:
        print("Required files not found. Please run tune_optuna.py first.")
        return
        
    proba = cal.predict_proba(Xva)[:, 1]
    pred = (proba >= 0.5).astype(int)
    
    print("\n--- Classification Report ---")
    print(classification_report(yva, pred, digits=3))
    
    print("\n--- Additional Metrics ---")
    print(f"ROC-AUC: {roc_auc_score(yva, proba):.4f}")
    print(f"Brier Score Loss: {brier_score_loss(yva, proba):.4f}")
    
    print("\n--- Confusion Matrix ---")
    print(confusion_matrix(yva, pred))
    
    print("\n--- Fairness Slices ---")
    # Evaluate AUC by school type to check for bias
    for grp, sub in Xva.groupby("school_type"):
        if len(sub) > 10:
            sub_y = yva.loc[sub.index]
            sub_p = cal.predict_proba(sub)[:, 1]
            auc = roc_auc_score(sub_y, sub_p)
            print(f"School Type: {grp:10s} | AUC: {auc:.4f}")

if __name__ == "__main__":
    evaluate_model()
