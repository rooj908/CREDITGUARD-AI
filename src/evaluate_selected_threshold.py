from pathlib import Path
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    precision_score,
    recall_score,
    f1_score
)

DATA = Path("data/processed")

X_train = pd.read_csv(DATA / "X_model_train_scaled.csv")
X_val = pd.read_csv(DATA / "X_validation_scaled.csv")

y_train = pd.read_csv(DATA / "y_model_train.csv").iloc[:, 0]
y_val = pd.read_csv(DATA / "y_validation.csv").iloc[:, 0]

model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train, y_train)

probabilities = model.predict_proba(X_val)[:, 1]
predictions = (probabilities >= 0.30).astype(int)

print("=" * 60)
print("CREDITGUARD AI - SELECTED THRESHOLD VALIDATION")
print("=" * 60)

print("\nSelected Threshold: 0.30")

print("\nConfusion Matrix:")
print(confusion_matrix(y_val, predictions))

print("\nClassification Report:")
print(classification_report(y_val, predictions, zero_division=0))

print("Precision:", round(precision_score(y_val, predictions), 4))
print("Recall:", round(recall_score(y_val, predictions), 4))
print("F1 Score:", round(f1_score(y_val, predictions), 4))

print("\nVALIDATION EVALUATION COMPLETED")
