# src/services/sessions.py
import secrets
from datetime import datetime, timedelta
from functools import wraps
from flask import request, redirect, url_for
import sqlite3

DB_PATH = "db.sqlite"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Durée de vie d'une session (24h)
SESSION_LIFETIME = timedelta(minutes=1440)

def generate_session_id():
    return secrets.token_hex(32)

def create_session(user_id: int) -> str:
    """Crée une session en BASE DE DONNÉES."""
    session_id = generate_session_id()
    created_at = datetime.now().isoformat()
    expires_at = (datetime.now() + SESSION_LIFETIME).isoformat()
    
    conn = get_db()
    conn.execute(
        "INSERT INTO sessions (session_id, user_id, created_at, expires_at) VALUES (?, ?, ?, ?)",
        (session_id, user_id, created_at, expires_at)
    )
    conn.commit()
    conn.close()
    return session_id

def get_session(session_id: str) -> dict | None:
    """Récupère la session depuis la BASE DE DONNÉES."""
    conn = get_db()
    row = conn.execute(
        "SELECT * FROM sessions WHERE session_id = ?", 
        (session_id,)
    ).fetchone()
    conn.close()

    if not row:
        return None

    # Transformation de l'objet Row en dictionnaire pour la compatibilité
    session = dict(row)
    
    # Vérification de l'expiration (SQLite stocke des strings, on reconvertit)
    expires_at = datetime.fromisoformat(session["expires_at"])
    if datetime.now() > expires_at:
        delete_session(session_id)
        return None

    return session

def delete_session(session_id: str) -> bool:
    """Supprime la session en BASE DE DONNÉES."""
    conn = get_db()
    cursor = conn.execute("DELETE FROM sessions WHERE session_id = ?", (session_id,))
    conn.commit()
    changes = cursor.rowcount # Nombre de lignes supprimées
    conn.close()
    return changes > 0

def get_current_user(request) -> str | None:
    session_id = request.cookies.get("session_id")
    if not session_id:
        return None

    session = get_session(session_id)
    if not session:
        return None

    return session["user_id"]

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        current_user = get_current_user(request)
        if not current_user:
            return redirect(url_for("auth.login_page"))
        return f(*args, **kwargs)
    return decorated_function