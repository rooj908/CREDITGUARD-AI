from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

DATA = Path("data/processed")

X = pd.read_csv(DATA / "X_train.csv")
y = pd.read_csv(DATA / "y_train.csv").iloc[:, 0]

X_train_new, X_val, y_train_new, y_val = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

X_train_new.to_csv(DATA / "X_model_train.csv", index=False)
X_val.to_csv(DATA / "X_validation.csv", index=False)

y_train_new.to_csv(DATA / "y_model_train.csv", index=False)
y_val.to_csv(DATA / "y_validation.csv", index=False)

print("=" * 55)
print("VALIDATION DATASET CREATED")
print("=" * 55)

print("\nModel training records:", len(X_train_new))
print("Validation records:", len(X_val))
print("Final test records:", len(pd.read_csv(DATA / "X_test.csv")))

print("\nValidation target distribution:")
print(y_val.value_counts())

print("\nValidation split completed.")
