import pyodbc

def get_connection():
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=100.114.219.127,1433;"  # Your Tailscale IP
        "DATABASE=SAMINC;"
        "UID=pyuser;"                   # The SQL user we created
        "PWD=PyUser123!;"               # The SQL password
        "TrustServerCertificate=yes;"
    )
    return conn