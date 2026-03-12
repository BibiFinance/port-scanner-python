from flask import Blueprint, render_template, request, redirect, url_for
from src.services.sessions import get_current_user

home_blueprint = Blueprint("home", __name__)

@home_blueprint.get("/")
def home():
    current_user = get_current_user(request)

    # Si déjà connecté → dashboard
    if current_user:
        return redirect(url_for("dashboard.dashboard"))

    return render_template("index.html")
