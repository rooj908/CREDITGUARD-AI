from pathlib import Path
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

DATA = Path("data/processed")

X_train = pd.read_csv(DATA / "X_model_train.csv")
X_val = pd.read_csv(DATA / "X_validation.csv")

# Fit imputer only on model training data
imputer = SimpleImputer(strategy="median")

X_train_imputed = imputer.fit_transform(X_train)
X_val_imputed = imputer.transform(X_val)

# Fit scaler only on model training data
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train_imputed)
X_val_scaled = scaler.transform(X_val_imputed)

# Save processed datasets
pd.DataFrame(
    X_train_scaled, columns=X_train.columns
).to_csv(DATA / "X_model_train_scaled.csv", index=False)

pd.DataFrame(
    X_val_scaled, columns=X_val.columns
).to_csv(DATA / "X_validation_scaled.csv", index=False)

print("=" * 55)
print("VALIDATION PREPROCESSING COMPLETED")
print("=" * 55)

print("Training shape:", X_train_scaled.shape)
print("Validation shape:", X_val_scaled.shape)

print("Training missing values:", pd.isna(X_train_scaled).sum())
print("Validation missing values:", pd.isna(X_val_scaled).sum())

print("\nTraining preprocessing fitted successfully.")
print("Validation transformed using training parameters.")
