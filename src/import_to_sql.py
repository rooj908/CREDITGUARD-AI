import pandas as pd
import pyodbc
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

file_path = "data/default of credit card clients.xls"

print("Reading original Excel dataset...")
df = pd.read_excel(file_path, header=1)

df.columns = [str(col).strip() for col in df.columns]

df.rename(
    columns={"default payment next month": "DEFAULT_NEXT_MONTH"},
    inplace=True
)

expected_columns = [
    "ID", "LIMIT_BAL", "SEX", "EDUCATION", "MARRIAGE", "AGE",
    "PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6",
    "BILL_AMT1", "BILL_AMT2", "BILL_AMT3", "BILL_AMT4",
    "BILL_AMT5", "BILL_AMT6",
    "PAY_AMT1", "PAY_AMT2", "PAY_AMT3", "PAY_AMT4",
    "PAY_AMT5", "PAY_AMT6", "DEFAULT_NEXT_MONTH"
]

if list(df.columns) != expected_columns:
    raise ValueError(
        "Dataset columns do not match staging table!\n"
        f"Found: {list(df.columns)}"
    )

if len(df) != 30000:
    raise ValueError(f"Expected 30000 rows, found {len(df)}")

if df["ID"].duplicated().any():
    raise ValueError("Duplicate customer IDs found!")

if df.isnull().any().any():
    raise ValueError("Missing values found. Import stopped.")

print("Dataset validation successful.")
print("Rows:", len(df))
print("Columns:", len(df.columns))

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=CREDITGUARD_AI;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

connection_url = URL.create(
    "mssql+pyodbc",
    query={"odbc_connect": connection_string}
)

engine = create_engine(connection_url, fast_executemany=True)

with engine.connect() as connection:
    existing = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM staging.CreditCardCustomers"
    ).scalar()

if existing > 0:
    raise ValueError(
        f"Staging table already contains {existing} rows. Import stopped."
    )

print("Importing 30000 records into SQL Server...")

df.to_sql(
    name="CreditCardCustomers",
    schema="staging",
    con=engine,
    if_exists="append",
    index=False,
    chunksize=1000
)

with engine.connect() as connection:
    total = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM staging.CreditCardCustomers"
    ).scalar()

print("IMPORT COMPLETED SUCCESSFULLY!")
print("Records imported:", total)

engine.dispose()
