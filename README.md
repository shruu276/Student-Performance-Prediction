# Student Performance Prediction System 🎓

![Student Performance Prediction](https://img.shields.io/badge/Status-Complete-success) ![Machine Learning](https://img.shields.io/badge/Domain-Machine%20Learning-blue) ![Data Science](https://img.shields.io/badge/Domain-Data%20Science-orange)

A complete industry-oriented machine learning system that predicts a student’s end-term performance (pass/fail) based on semester-long signals like attendance, study hours, and assignment scores. It features a robust ML pipeline, a FastAPI serving layer, and a Next.js visualization dashboard.

---

## 1️⃣ Project Explanation

### What is Student Performance Prediction?
It is the process of using historical and current academic data to forecast how well a student will perform at the end of a course or semester. 

### Why it is important?
Early identification of at-risk students allows educational institutions to provide targeted support, improving pass rates and student success.

### How it is used in the Industry (EdTech/Universities):
- **Identifying weak students:** Flagging learners who are likely to fail or drop out.
- **Improving academic performance:** Recommending resources before exams.
- **Personalized learning:** Tailoring the difficulty of coursework based on predicted capability.
- **Dropout prevention:** Triggering advisor interventions early in the semester.

### Explanation
- **Simple Explanation:** Imagine a teacher who can look at a student's attendance and quiz scores in the first month and accurately guess if they will pass the final exam. This system does exactly that using mathematics and data.
- **Technical Explanation:** We frame this as a supervised classification problem. We extract features (numerical and categorical) from raw student logs, train an XGBoost classification model, calibrate its probabilities, and serve predictions via a REST API to a frontend dashboard.

**Workflow:**
`Student Data → Preprocessing → Model Training → Prediction → Insights/Interventions`

---

## 2️⃣ Tech Stack Options

Here are three ways to build this:

- **Option A (Easy):** Scikit-Learn (Logistic Regression) + Pandas + Jupyter Notebooks. *Good for basics, but not production-ready.*
- **Option B (Intermediate):** Scikit-Learn/XGBoost + Streamlit + SQLite. *Good for quick prototypes.*
- **Option C (Advanced - Selected):** XGBoost + Optuna (tuning) + FastAPI (backend) + Next.js (frontend) + Docker. *Industry-standard MLOps approach.*

**We selected Option C** because it maps cleanly to modern Data Science and MLOps roles, showcasing end-to-end pipeline creation, API serving, and real-time inference.

---

## 3️⃣ Project Architecture

**Input:**
- Student data (study hours, attendance, marks, demographics).

**Processing:**
- Data Cleaning, handling missing values, scaling numeric features, and one-hot encoding categorical features.

**Model:**
- XGBoost Classifier, tuned with Optuna, calibrated with Isotonic Regression for accurate risk probabilities.

**Output:**
- Predicted performance (`at_risk`: boolean, `risk_prob`: float).

```mermaid
graph TD
    A[Student Data CSV] --> B[Data Ingestion & Validation]
    B --> C[Preprocessing Pipeline]
    C --> D[Model Training XGBoost]
    D --> E[Model Registry / joblib]
    E --> F[FastAPI Backend]
    F --> G[Next.js Dashboard]
    H[Advisors/Teachers] --> G
```

---

## 4️⃣ Implementation Plan

1. **Setup:** Define folder structure and virtual environment.
2. **Data:** Generate synthetic realistic student data (`00_simulate_data.py`).
3. **Cleaning/Ingestion:** Enforce schemas and save as Parquet (`01_ingest.py`).
4. **EDA:** Analyze feature distributions and prevent data leakage (`02_eda.py`).
5. **Feature Engineering:** Build scikit-learn pipelines for transformations (`pipeline.py`).
6. **Model:** Train baselines (`train_baselines.py`), tune XGBoost with Optuna (`tune_optuna.py`).
7. **Evaluation:** Calculate F1, ROC-AUC, Brier score, and SHAP values (`evaluate.py`).
8. **Prediction/Serving:** Wrap the model in FastAPI (`serving/app.py`).
9. **Visualization:** Build a React/Next.js UI (`apps/web`).
10. **GitHub/Docker:** Containerize and document for portfolio presentation.

---

## 5️⃣ Folder Structure

```text
Student-Performance-Prediction/
│
├── data/                  # Raw and processed datasets
├── notebooks/             # Exploratory Jupyter Notebooks
├── src/                   # Core Python ML scripts
│   ├── 00_simulate_data.py
│   ├── 01_ingest.py
│   ├── 02_eda.py
│   ├── pipeline.py
│   ├── train_baselines.py
│   ├── tune_optuna.py
│   └── evaluate.py
├── models/                # Serialized model artifacts (.joblib)
├── serving/               # FastAPI backend
│   └── app.py
├── apps/                  # Next.js frontend
│   └── web/
├── Dockerfile             # Container configuration
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

## 6️⃣ Installation Guide

### Prerequisites
- Python 3.10+
- Node.js 18+ (for frontend)

### Backend Setup
```bash
# Clone repository
git clone https://github.com/yourusername/Student-Performance-Prediction.git
cd Student-Performance-Prediction

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Frontend Setup
```bash
cd apps/web
npm install
```

---

## 7️⃣ Full Code Execution

The codebase is split into modular scripts in the `src/` directory. See the **Run Project** section below for execution order.

---

## 8️⃣ Virtual Simulation

Since real school data is highly protected under privacy laws (FERPA/GDPR), this project uses **Virtual Simulation**. 
- `00_simulate_data.py` generates 5,000 synthetic student profiles. 
- It creates realistic correlations (e.g., high attendance and study hours positively correlate with higher assignment scores and passing the class).
- It injects missing values and noise to simulate real-world messy data.

---

## 9️⃣ Run Project

Follow these steps to run the complete pipeline:

1. **Generate Data:** `python src/00_simulate_data.py`
2. **Ingest & Validate:** `python src/01_ingest.py`
3. **EDA:** `python src/02_eda.py`
4. **Train Baselines:** `python src/train_baselines.py`
5. **Tune & Save Model:** `python src/tune_optuna.py`
6. **Evaluate:** `python src/evaluate.py`

**Start the FastAPI Backend:**
```bash
uvicorn serving.app:app --host 0.0.0.0 --port 8000 --reload
```

**Start the Next.js Frontend:**
```bash
cd apps/web
npm run dev
```
Navigate to `http://localhost:3000` to view the dashboard.

---

## 🔟 GitHub Setup

1. Initialize repository: `git init`
2. Add files: `git add .`
3. Commit: `git commit -m "Initial commit: Complete End-to-End ML Pipeline"`
4. Push: `git branch -M main`, `git remote add origin <URL>`, `git push -u origin main`

---

## 1️⃣1️⃣ README
*(This document itself serves as the comprehensive README.)*

---

## 1️⃣2️⃣ Proof Strategy (Day-wise Plan for LinkedIn/GitHub)

- **Day 1:** Post about framing the problem and generating synthetic educational data. Highlight the data schema.
- **Day 2:** Share your baseline model results and the importance of preventing data leakage in ML.
- **Day 3:** Discuss Hyperparameter tuning using Optuna and probability calibration (Why raw model scores aren't true probabilities).
- **Day 4:** Post about MLOps: Serving the model with FastAPI and testing endpoints.
- **Day 5:** Share a video/screenshot of the Next.js dashboard predicting student risk in real-time. Link to your GitHub repo!

---

## 1️⃣3️⃣ Screenshots

*(After running the project locally, add screenshots of the following here:)*
1. CLI output of Optuna tuning and ROC-AUC scores.
2. FastAPI `/docs` Swagger UI interface.
3. The Next.js dashboard showing a student profile and their "At Risk" prediction.
