from pathlib import Path
import pandas as pd
from sklearn.impute import SimpleImputer

DATA = Path("data/processed")

X_train = pd.read_csv(DATA / "X_train.csv")
X_test = pd.read_csv(DATA / "X_test.csv")

print("=" * 55)
print("CREDITGUARD AI - MISSING VALUE IMPUTATION")
print("=" * 55)

missing_columns = X_train.columns[
    X_train.isnull().any()
].tolist()

print("\nColumns requiring imputation:")
print(missing_columns)

if missing_columns:
    imputer = SimpleImputer(strategy="median")

    X_train[missing_columns] = imputer.fit_transform(
        X_train[missing_columns]
    )

    X_test[missing_columns] = imputer.transform(
        X_test[missing_columns]
    )

    print("\nTraining median values:")
    for column, median in zip(
        missing_columns,
        imputer.statistics_
    ):
        print(f"{column}: {median:.6f}")

X_train.to_csv(DATA / "X_train_imputed.csv", index=False)
X_test.to_csv(DATA / "X_test_imputed.csv", index=False)

print("\nRemaining missing values:")
print("Training:", X_train.isnull().sum().sum())
print("Testing:", X_test.isnull().sum().sum())

print("\nTraining shape:", X_train.shape)
print("Testing shape:", X_test.shape)

print("\nIMPUTATION COMPLETED")
print("Original train/test files remain unchanged.")
