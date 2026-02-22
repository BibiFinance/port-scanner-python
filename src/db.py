import sqlite3

DB_PATH = "users.sqlite"

def get_db_connection():
    """
    Renvoie une connexion SQLite vers la base de données.
    À utiliser partout dans le projet pour interagir avec la DB.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Permet d'accéder aux colonnes par nom
    return conn