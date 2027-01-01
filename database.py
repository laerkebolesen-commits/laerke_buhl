from pathlib import Path
import sqlite3

def create_database():
    """Creates a database and uses Path.cwd() to create the file the same place this database-file is.
    Tables are created for both log-formats and their field-names and datatypes of the field.
    """
    project = Path.cwd()

    database_folder = project / "database"
    database_folder.mkdir(exist_ok=True)
    database_path = database_folder / "security_logs.db"
    connection = sqlite3.connect(database_path)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS linux_logs (
                event_id INTEGER PRIMARY KEY,
                month TEXT,
                day INTEGER,
                time TEXT,
                hostname TEXT,
                process TEXT,
                pid INTEGER,
                message TEXT
            )
        """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS b2b_api_logs (
            event_id INTEGER PRIMARY KEY,
            timestamp TEXT,
            client_id TEXT,
            source_ip TEXT,
            action TEXT,
            request_id TEXT,
            auth_status TEXT,
            result TEXT,
            order_id TEXT,
            product_id TEXT,
            quantity INTEGER,
            reason TEXT
            )
        """)
    
    connection.close()
    return database_path

def save_linux_events(database_path, linux_events):
    """saves linux log events to the database"""
    connection = sqlite3.connect(database_path)
    for event in linux_events:
        connection.execute(
            """
            INSERT INTO linux_logs
                (month, day, time, hostname, process, pid, message)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                event["month"],
                event["day"],
                event["time"],
                event["hostname"],
                event["process"],
                event["pid"],
                event["message"]
            )
        )
    connection.commit()
    connection.close()

def save_api_events(database_path, b2b_api_events):
    """saves api log events to the database"""
    connection = sqlite3.connect(database_path)
    for event in b2b_api_events:
        connection.execute(
            """
            INSERT INTO b2b_api_logs
                (timestamp, client_id, source_ip, action, request_id, auth_status, result, order_id, product_id, quantity, reason)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (event["timestamp"],
             event["client_id"],
             event["source_ip"],
             event["action"],
             event["request_id"],
             event["auth_status"],
             event["result"],
             event["order_id"],
             event["product_id"],
             event["quantity"],
             event["reason"])
        )
    connection.commit()
    connection.close()

def display_linux_events(database_path):
    connection = sqlite3.connect(database_path)
    cursor = connection.execute("SELECT * FROM linux_logs")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    connection.close()

def display_api_events(database_path):
    connection = sqlite3.connect(database_path)
    cursor = connection.execute("SELECT * FROM b2b_api_logs")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    connection.close()