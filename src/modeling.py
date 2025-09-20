"""Train simple baseline models and save metrics/artifacts."""
from pathlib import Path
import json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, roc_auc_score
from .utils import get_engine

ARTIFACTS_DIR = Path("data/processed")
ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

FEATURES = [
    "civics_participation_rate",
    "pct_ell", "pct_frl", "pct_swd",
    "pct_hispanic", "pct_black", "pct_white", "pct_asian",
    "attendance_rate", "student_teacher_ratio", "expenditure_per_pupil",
]
TARGET = "meets_target"

def load_data():
    engine = get_engine()
    with engine.begin() as conn:
        df = pd.read_sql("SELECT * FROM analytics", conn)
    df = df.dropna(subset=[TARGET] + FEATURES)
    return df

def train_and_eval(df: pd.DataFrame):
    X = df[FEATURES]; y = df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
    models = {
        "log_reg": Pipeline([("scaler", StandardScaler()), ("clf", LogisticRegression(max_iter=1000))]),
        "tree": DecisionTreeClassifier(max_depth=5, random_state=42)
    }
    results = {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        proba = model.predict_proba(X_test)[:, 1] if hasattr(model, "predict_proba") else model.predict(X_test)
        auc = roc_auc_score(y_test, proba)
        y_pred = (proba >= 0.5).astype(int) if getattr(proba, "ndim", 1) > 1 else proba
        report = classification_report(y_test, y_pred, output_dict=True)
        results[name] = {"auc": float(auc), "report": report}
    (ARTIFACTS_DIR / "metrics.json").write_text(json.dumps(results, indent=2))
    print("Trained models. Metrics saved to data/processed/metrics.json")

if __name__ == "__main__":
    df = load_data()
    train_and_eval(df)
