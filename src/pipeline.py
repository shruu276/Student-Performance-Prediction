from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

NUM = [
    "prior_gpa", "attendance_pct", "quiz_avg", "assign_avg", "midterm",
    "study_hours_wk", "on_time_submit_pct", "lms_logins_wk", "forum_posts", "commute_min"
]

CAT = ["gender", "school_type", "parent_edu"]

# Numeric pipeline: Impute missing values with median, then scale
num_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical pipeline: Impute missing values with most frequent, then one-hot encode
cat_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("ohe", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
])

# Combine pipelines
pre = ColumnTransformer([
    ("num", num_pipe, NUM),
    ("cat", cat_pipe, CAT)
])
