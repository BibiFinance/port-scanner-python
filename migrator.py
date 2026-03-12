import sqlite3
import os
import argparse
from datetime import datetime

DB_NAME = "db.sqlite"
MIGRATIONS_DIR = "migrations"

def get_db_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    """Crée la table de suivi des versions si elle n'existe pas."""
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS migrator_version (
            version TEXT PRIMARY KEY,
            applied_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def get_current_version():
    conn = get_db_connection()
    res = conn.execute("SELECT version FROM migrator_version ORDER BY version DESC LIMIT 1").fetchone()
    conn.close()
    return res[0] if res else None

def parse_migration(filename):
    """Extrait les blocs UP et DOWN d'un fichier SQL."""
    filepath = os.path.join(MIGRATIONS_DIR, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    try:
        parts_up = content.split('-- UP')[1].split('-- DOWN')[0].strip()
        parts_down = content.split('-- DOWN')[1].strip()
        return parts_up, parts_down
    except IndexError:
        print(f"Erreur : Format invalide dans {filename} (marqueurs -- UP ou -- DOWN manquants).")
        return None, None

def create(name):
    """Crée un nouveau fichier .sql vide avec le bon numéro."""
    if not os.path.exists(MIGRATIONS_DIR):
        os.makedirs(MIGRATIONS_DIR)
        
    files = sorted([f for f in os.listdir(MIGRATIONS_DIR) if f.endswith('.sql')])
    next_num = 1
    if files:
        last_file = files[-1]
        next_num = int(last_file.split('_')[0]) + 1
    
    version_str = f"{next_num:03}"
    filename = f"{version_str}_{name.replace(' ', '_')}.sql"
    filepath = os.path.join(MIGRATIONS_DIR, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write("-- UP\n\n\n-- DOWN\n\n")
    print(f"Migration créée: {filepath}")

def status():
    """Affiche l'état des migrations."""
    init_db()
    current = get_current_version()
    files = sorted([f for f in os.listdir(MIGRATIONS_DIR) if f.endswith('.sql')])
    
    print(f"{'Version':<10} {'Fichier':<40} {'Statut':<10}")
    print("-" * 65)
    
    for f in files:
        version = f.split('_')[0]
        statut = "appliquée" if current and version <= current else "en attente"
        print(f"{version:<10} {f:<40} {statut:<10}")

def up():
    """Applique toutes les migrations en attente."""
    init_db()
    current = get_current_version()
    files = sorted([f for f in os.listdir(MIGRATIONS_DIR) if f.endswith('.sql')])
    
    count = 0
    conn = get_db_connection()
    for f in files:
        version = f.split('_')[0]
        if current is None or version > current:
            print(f"Applying {f}...")
            sql_up, _ = parse_migration(f)
            if sql_up:
                try:
                    conn.executescript(sql_up)
                    conn.execute("INSERT OR REPLACE INTO migrator_version (version, applied_at) VALUES (?, ?)", 
                                 (version, datetime.now().isoformat()))
                    conn.commit()
                    print("  -> OK")
                    count += 1
                except sqlite3.Error as e:
                    print(f"  -> ERREUR SQL : {e}")
                    conn.rollback()
                    break
    conn.close()
    print(f"\n{count} migration(s) appliquée(s).")

def down():
    """Annule la dernière migration appliquée."""
    init_db()
    current = get_current_version()
    if not current:
        print("Aucune migration à annuler.")
        return

    files = sorted([f for f in os.listdir(MIGRATIONS_DIR) if f.startswith(current)])
    if not files:
        print(f"Erreur : Fichier pour la version {current} introuvable.")
        return
    
    filename = files[0]
    print(f"Rollback {filename}...")
    _, sql_down = parse_migration(filename)
    
    if sql_down:
        conn = get_db_connection()
        try:
            conn.executescript(sql_down)
            conn.execute("DELETE FROM migrator_version WHERE version = ?", (current,))
            conn.commit()
            print("  -> OK")
        except sqlite3.Error as e:
            print(f"  -> ERREUR SQL : {e}")
            conn.rollback()
        finally:
            conn.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Outil de migration SQLite")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("status")
    subparsers.add_parser("up")
    subparsers.add_parser("down")
    create_parser = subparsers.add_parser("create")
    create_parser.add_argument("name", help="Nom descriptif")

    args = parser.parse_args()

    if args.command == "status":
        status()
    elif args.command == "create": create(args.name)
    elif args.command == "up": up()
    elif args.command == "down": down()
    else: parser.print_help()