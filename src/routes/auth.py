from flask import Blueprint, render_template, request, redirect, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from src.services.users import get_user_by_username, create_user, user_exists
from src.services.sessions import create_session, delete_session

auth_blueprint = Blueprint("auth", __name__)

# ... (code du register inchangé)


@auth_blueprint.post("/login")
def post_login():
    form = request.form.to_dict()
    username = form.get("username")
    password = form.get("password")

    user = get_user_by_username(username)
    if user is None:
        return redirect(url_for("auth.login_page"))

    if not check_password_hash(user["password"], password):
        return redirect(url_for("auth.login_page"))

    # Créer une session pour l'utilisateur
    session_id = create_session(username)

    # Créer la réponse avec le cookie de session
    response = redirect(url_for("dashboard.dashboard"))
    response.set_cookie(
        "session_id",
        session_id,
        httponly=True,      # Non accessible via JavaScript
        samesite="Lax",     # Protection CSRF basique
        max_age=86400,      # 24 heures en secondes
        secure=True,
    )

    return response

@auth_blueprint.get("/login")
def login_page():
    return render_template("login.html")

@auth_blueprint.get("/logout")
def logout():
    # Récupérer le session_id depuis le cookie
    session_id = request.cookies.get("session_id")

    if session_id:
        # Supprimer la session côté serveur
        delete_session(session_id)

    # Créer une réponse qui supprime le cookie
    response = redirect(url_for("auth.login_page"))
    response.delete_cookie("session_id")

    return response


@auth_blueprint.get("/register")
def register_page():
    return render_template("register.html")

@auth_blueprint.post("/register")
def post_register():
    form = request.form.to_dict()
    username = form.get("username")
    password = form.get("password")

    # Vérifier si l'utilisateur existe déjà
    if user_exists(username):
        print(">>> User already exists:", username)
        return redirect(url_for("auth.register_page"))
    
    print(f"[LOGIN] Compte trouvé : {username}")

    # Créer l'utilisateur
    hashed_password = generate_password_hash(password)
    create_user(username, hashed_password)

    # Rediriger vers la page de login
    return redirect(url_for("auth.login_page"))