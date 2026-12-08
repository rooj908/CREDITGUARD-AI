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

DATA = "data/processed/"

X_train = pd.read_csv(DATA + "X_model_train.csv")
y_train = pd.read_csv(DATA + "y_model_train.csv").iloc[:, 0]

X_test = pd.read_csv(DATA + "X_test.csv")
y_test = pd.read_csv(DATA + "y_test.csv").iloc[:, 0]

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    min_samples_leaf=5,
    class_weight="balanced",
    random_state=42,
    n_jobs=1
)

print("Training Random Forest on model training data...")
model.fit(X_train, y_train)

joblib.dump(model, "models/random_forest_final.joblib")

probabilities = model.predict_proba(X_test)[:, 1]
predictions = (probabilities >= 0.50).astype(int)

print("\n" + "=" * 60)
print("RANDOM FOREST - TEST EVALUATION")
print("=" * 60)

print(f"Accuracy:  {accuracy_score(y_test, predictions):.4f}")
print(f"Precision: {precision_score(y_test, predictions):.4f}")
print(f"Recall:    {recall_score(y_test, predictions):.4f}")
print(f"F1 Score:  {f1_score(y_test, predictions):.4f}")
print(f"ROC-AUC:   {roc_auc_score(y_test, probabilities):.4f}")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nModel saved: models/random_forest_final.joblib")
