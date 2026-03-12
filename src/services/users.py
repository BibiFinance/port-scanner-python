from src.db import get_db_connection

def get_user_by_username(username):
    conn = get_db_connection()
    # On utilise Row pour pouvoir accéder aux données par nom de colonne : user['username']
    conn.row_factory = sqlite3.Row 
    cursor = conn.cursor()
    # Correction : "users" au lieu de "user"
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    return user

def user_exists(username):
    return get_user_by_username(username) is not None

def create_user(username, password_hash):
    conn = get_db_connection()
    cursor = conn.cursor()
    # Grâce au "DEFAULT CURRENT_TIMESTAMP" de la migration 003, 
    # SQLite remplit tout seul la colonne created_at !
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password_hash)
    )
    conn.commit()
    conn.close()