import os
import pyodbc


def get_sql_server_connection():
    """Connect only when SQL Server settings are provided in .env/secrets."""
    server = os.getenv("DB_SERVER")
    database = os.getenv("DB_DATABASE")
    username = os.getenv("DB_USERNAME")
    password = os.getenv("DB_PASSWORD")
    driver = os.getenv("DB_DRIVER", "ODBC Driver 18 for SQL Server")
    trust_cert = os.getenv("DB_TRUST_SERVER_CERTIFICATE", "yes")

    if not all([server, database, username, password]):
        raise RuntimeError(
            "SQL Server credentials are not configured. "
            "Set DB_SERVER, DB_DATABASE, DB_USERNAME and DB_PASSWORD."
        )

    connection_string = (
        f"DRIVER={{{driver}}};"
        f"SERVER={server};DATABASE={database};"
        f"UID={username};PWD={password};"
        f"TrustServerCertificate={trust_cert};"
    )
    return pyodbc.connect(connection_string, timeout=10)
