import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "db.sqlite")

print(">>> LOADING DB MODULE FROM:", __file__)
print(">>> EXPECTED DB PATH:", DB_PATH)

def get_db_connection():
    print(">>> get_db_connection() CALLED — USING:", DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn