import pandas as pd
import os

SCHEMA = {
    "student_id": "string",
    "gender": "category",
    "school_type": "category",
    "prior_gpa": "float64",
    "attendance_pct": "float64",
    "quiz_avg": "float64",
    "assign_avg": "float64",
    "midterm": "float64",
    "study_hours_wk": "float64",
    "on_time_submit_pct": "float64",
    "lms_logins_wk": "float64",
    "forum_posts": "float64",
    "parent_edu": "category",
    "commute_min": "float64",
    "final_score": "float64",
    "final_grade_band": "category",
    "passed": "int64"
}

def ingest_data():
    print("Ingesting data...")
    input_path = "data/students.csv"
    output_path = "data/students.parquet"
    
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"File {input_path} not found. Please run 00_simulate_data.py first.")
        
    df = pd.read_csv(input_path)
    
    # Enforce schema
    df = df.astype({k: v for k, v in SCHEMA.items() if k in df.columns})
    
    # Save as Parquet
    df.to_parquet(output_path)
    
    print(f"Data shape: {df.shape}")
    print("\nMissing values per column:")
    print(df.isna().mean().sort_values(ascending=False).head())
    print(f"\nData saved to {output_path}")

if __name__ == "__main__":
    ingest_data()
