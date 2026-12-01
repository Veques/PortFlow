import sqlite3
from pathlib import Path

def get_connection():

    db_dir = Path(__file__).parent
    db_dir.mkdir(parents=True, exist_ok=True)

    db_path = db_dir / "portflow.db"
    connection = sqlite3.connect(db_path)

    connection.execute("PRAGMA foreign_keys = ON")
    connection.row_factory = sqlite3.Row

    return connection

