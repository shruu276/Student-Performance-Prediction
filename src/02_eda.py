import pandas as pd
import os

def perform_eda():
    print("Performing EDA...")
    input_path = "data/students.parquet"
    
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"File {input_path} not found. Please run 01_ingest.py first.")
        
    df = pd.read_parquet(input_path)
    
    feature_cols = [
        "prior_gpa", "attendance_pct", "quiz_avg", "assign_avg", "midterm",
        "study_hours_wk", "on_time_submit_pct", "lms_logins_wk", "forum_posts",
        "parent_edu", "school_type", "gender", "commute_min"
    ]
    target = "passed"
    
    # Leakage check: Ensure final_score and final_grade_band are NOT in features
    leakage_cols = ["final_score", "final_grade_band"]
    for col in leakage_cols:
        if col in feature_cols:
            raise ValueError(f"Data Leakage Detected: {col} should not be a feature.")
            
    print("\nFeature Summary:")
    print(df[feature_cols + [target]].describe(include="all").T)
    
    print("\nClass Balance (Target: passed):")
    print(df[target].value_counts(normalize=True))

if __name__ == "__main__":
    perform_eda()
