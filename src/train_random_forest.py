from pathlib import Path
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

DATA = Path("data/processed")
MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)

X_train = pd.read_csv(DATA / "X_model_train.csv")
X_val = pd.read_csv(DATA / "X_validation.csv")

y_train = pd.read_csv(DATA / "y_model_train.csv").iloc[:, 0]
y_val = pd.read_csv(DATA / "y_validation.csv").iloc[:, 0]

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    min_samples_leaf=5,
    class_weight="balanced",
    random_state=42,
    n_jobs=1
)

print("Training Random Forest...")
model.fit(X_train, y_train)

probabilities = model.predict_proba(X_val)[:, 1]
predictions = (probabilities >= 0.50).astype(int)

print("\n" + "=" * 60)
print("CREDITGUARD AI - RANDOM FOREST")
print("=" * 60)

print("\nVALIDATION PERFORMANCE")
print("Accuracy:", round(accuracy_score(y_val, predictions), 4))
print("Precision:", round(precision_score(y_val, predictions), 4))
print("Recall:", round(recall_score(y_val, predictions), 4))
print("F1 Score:", round(f1_score(y_val, predictions), 4))
print("ROC-AUC:", round(roc_auc_score(y_val, probabilities), 4))

print("\nCONFUSION MATRIX")
print(confusion_matrix(y_val, predictions))

print("\nCLASSIFICATION REPORT")
print(classification_report(y_val, predictions, zero_division=0))

joblib.dump(model, MODEL_DIR / "random_forest_baseline.joblib")

print("\nModel saved: models/random_forest_baseline.joblib")
print("RANDOM FOREST TRAINING COMPLETED")
