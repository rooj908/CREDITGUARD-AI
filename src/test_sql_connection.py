import pyodbc

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=CREDITGUARD_AI;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

try:
    conn = pyodbc.connect(connection_string, timeout=10)
    cursor = conn.cursor()
    cursor.execute("SELECT DB_NAME()")
    print("SQL SERVER CONNECTION SUCCESSFUL!")
    print("Connected Database:", cursor.fetchone()[0])
    conn.close()
except Exception as e:
    print("CONNECTION FAILED:")
    print(e)
