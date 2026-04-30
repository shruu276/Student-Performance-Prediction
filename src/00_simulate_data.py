import pandas as pd
import numpy as np
import os

def simulate_student_data(n_students=5000, random_state=42):
    np.random.seed(random_state)
    
    # 1. Base IDs and demographics
    student_id = [f"STU_{i:05d}" for i in range(1, n_students + 1)]
    gender = np.random.choice(["M", "F", "Other"], size=n_students, p=[0.48, 0.48, 0.04])
    school_type = np.random.choice(["Public", "Private"], size=n_students, p=[0.7, 0.3])
    parent_edu = np.random.choice(["High School", "Bachelors", "Masters", "PhD"], size=n_students, p=[0.4, 0.4, 0.15, 0.05])
    commute_min = np.random.normal(loc=30, scale=15, size=n_students).clip(5, 120)
    
    # 2. Base academic capability (latent variable to create correlation)
    capability = np.random.normal(loc=0, scale=1, size=n_students)
    
    # 3. Behavioral/Engagement Features
    attendance_pct = np.clip(np.random.normal(loc=75, scale=15, size=n_students) + capability * 10, 0, 100)
    study_hours_wk = np.clip(np.random.normal(loc=10, scale=5, size=n_students) + capability * 3, 0, 40)
    lms_logins_wk = np.clip(np.random.normal(loc=5, scale=3, size=n_students) + capability * 2, 0, 20)
    forum_posts = np.clip(np.random.poisson(lam=2, size=n_students) + capability * 1.5, 0, 15)
    on_time_submit_pct = np.clip(attendance_pct * 0.8 + np.random.normal(0, 10, n_students), 0, 100)
    
    # 4. Past & Mid-semester scores
    prior_gpa = np.clip(np.random.normal(loc=2.8, scale=0.6, size=n_students) + capability * 0.4, 0, 4.0)
    quiz_avg = np.clip(prior_gpa * 20 + study_hours_wk * 0.5 + np.random.normal(0, 10, n_students), 0, 100)
    assign_avg = np.clip(on_time_submit_pct * 0.8 + np.random.normal(10, 10, n_students), 0, 100)
    midterm = np.clip(quiz_avg * 0.4 + assign_avg * 0.4 + np.random.normal(10, 10, n_students), 0, 100)
    
    # 5. Target / Final outcomes (dependent on everything)
    final_score = np.clip(midterm * 0.5 + attendance_pct * 0.2 + study_hours_wk * 0.5 + np.random.normal(10, 5, n_students), 0, 100)
    
    # Add some noise/missing values to simulate real world
    missing_indices = np.random.choice(n_students, size=int(n_students * 0.05), replace=False)
    study_hours_wk[missing_indices] = np.nan
    
    # Formulate grade bands and pass/fail
    def get_grade(score):
        if score >= 90: return 'A'
        if score >= 80: return 'B'
        if score >= 70: return 'C'
        if score >= 60: return 'D'
        return 'F'
        
    final_grade_band = [get_grade(s) for s in final_score]
    passed = [1 if s >= 60 else 0 for s in final_score]
    
    # Combine into DataFrame
    df = pd.DataFrame({
        "student_id": student_id,
        "gender": gender,
        "school_type": school_type,
        "parent_edu": parent_edu,
        "commute_min": commute_min,
        "prior_gpa": prior_gpa,
        "attendance_pct": attendance_pct,
        "study_hours_wk": study_hours_wk,
        "lms_logins_wk": lms_logins_wk,
        "forum_posts": forum_posts,
        "on_time_submit_pct": on_time_submit_pct,
        "quiz_avg": quiz_avg,
        "assign_avg": assign_avg,
        "midterm": midterm,
        "final_score": final_score,
        "final_grade_band": final_grade_band,
        "passed": passed
    })
    
    return df

if __name__ == "__main__":
    print("Simulating student data...")
    df = simulate_student_data()
    
    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)
    
    # Save to CSV
    output_path = "data/students.csv"
    df.to_csv(output_path, index=False)
    print(f"Data successfully generated and saved to {output_path}")
    print(df.head())
    print("\nClass Balance:")
    print(df["passed"].value_counts(normalize=True))
