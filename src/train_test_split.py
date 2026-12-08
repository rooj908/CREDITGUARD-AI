from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

SOURCE = Path("data/processed/creditguard_ml_features.csv")
OUTPUT = Path("data/processed")
OUTPUT.mkdir(parents=True, exist_ok=True)

print("=" * 55)
print("CREDITGUARD AI - TRAIN TEST SPLIT")
print("=" * 55)

df = pd.read_csv(SOURCE)

TARGET = "default payment next month"

X = df.drop(columns=[TARGET])
y = df[TARGET]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Save training and testing datasets separately
X_train.to_csv(OUTPUT / "X_train.csv", index=False)
X_test.to_csv(OUTPUT / "X_test.csv", index=False)
y_train.to_csv(OUTPUT / "y_train.csv", index=False)
y_test.to_csv(OUTPUT / "y_test.csv", index=False)

print("\nTRAINING DATA")
print("Rows:", len(X_train))
print("Features:", X_train.shape[1])

print("\nTESTING DATA")
print("Rows:", len(X_test))
print("Features:", X_test.shape[1])

print("\nTRAINING TARGET DISTRIBUTION")
print(y_train.value_counts())
print("\nTraining percentages:")
print((y_train.value_counts(normalize=True) * 100).round(2))

print("\nTESTING TARGET DISTRIBUTION")
print(y_test.value_counts())
print("\nTesting percentages:")
print((y_test.value_counts(normalize=True) * 100).round(2))

print("\nMissing values in training:")
print(X_train.isnull().sum()[X_train.isnull().sum() > 0])

print("\nMissing values in testing:")
print(X_test.isnull().sum()[X_test.isnull().sum() > 0])

print("\nTRAIN TEST SPLIT COMPLETED")
print("Random State: 42")
print("Test Size: 20%")
print("Stratification: Enabled")
print("\nOriginal datasets remain unchanged.")
