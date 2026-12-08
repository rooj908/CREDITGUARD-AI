from pathlib import Path
import pandas as pd
from sklearn.preprocessing import StandardScaler

DATA = Path("data/processed")

X_train = pd.read_csv(DATA / "X_train_imputed.csv")
X_test = pd.read_csv(DATA / "X_test_imputed.csv")

print("=" * 55)
print("CREDITGUARD AI - FEATURE SCALING")
print("=" * 55)

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

train_scaled = pd.DataFrame(
    X_train_scaled,
    columns=X_train.columns
)

test_scaled = pd.DataFrame(
    X_test_scaled,
    columns=X_test.columns
)

train_scaled.to_csv(DATA / "X_train_scaled.csv", index=False)
test_scaled.to_csv(DATA / "X_test_scaled.csv", index=False)

print("\nTraining shape:", train_scaled.shape)
print("Testing shape:", test_scaled.shape)

print("\nTraining scaled feature statistics:")
print(train_scaled.describe().loc[["mean", "std"]].round(3))

print("\nTesting sample:")
print(test_scaled.head(5).round(3).to_string(index=False))

print("\nFEATURE SCALING COMPLETED")
print("Scaler fitted on training data only.")
