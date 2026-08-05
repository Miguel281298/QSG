import sqlite3
from utils.resources import database_path

def get_connection():
    conn = sqlite3.connect(database_path())
    conn.row_factory = sqlite3.Row
    return conn