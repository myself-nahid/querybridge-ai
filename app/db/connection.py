import pyodbc

def get_connection():
    # Using the exact string that worked in your test_db.py
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost,1433;"
        "DATABASE=SAMINC;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    return conn