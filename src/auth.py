from flask import Blueprint, render_template, request, redirect, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from src.db import USERS # On importe le dictionnaire de db.py

auth_blueprint = Blueprint("auth", __name__)

# ÉTAPE 2 : Inscription
@auth_blueprint.get("/register")
def register_page():
    return render_template("register.html")

@auth_blueprint.post("/register")
def post_register():
    form = request.form.to_dict()
    username = form.get("username")
    password = form.get("password")

    # Vérifier si l'utilisateur existe déjà
    if username in USERS:
        return redirect(url_for("auth.register_page"))

    # Hachage et stockage
    secure_password = generate_password_hash(password)
    USERS[username] = secure_password
    
    return redirect(url_for("auth.login_page"))

# ÉTAPE 3 : Connexion
@auth_blueprint.get("/login")
def login_page():
    return render_template("login.html")

@auth_blueprint.post("/login")
def post_login():
    form = request.form.to_dict()
    username = form.get("username")
    password = form.get("password")

    # Vérifier si l'utilisateur existe
    if username not in USERS:
        return redirect(url_for("auth.login_page"))

    # Comparer le mot de passe haché
    secure_password = USERS[username]
    if check_password_hash(secure_password, password):
        return redirect(url_for("forms.home")) # Redirection vers l'accueil
    else:
        return redirect(url_for("auth.login_page"))