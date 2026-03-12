import ipaddress

from flask import Blueprint, render_template, request, url_for
from src.services.sessions import get_current_user
from src.services.sessions import login_required




dashboard_blueprint = Blueprint("dashboard", __name__)


def valid_ipv4_address(value):
    try:
        ipaddress.IPv4Address(value)
        return value
    except ipaddress.AddressValueError:
        raise ValueError(f"{value} is not a valid IPv4 address.")


def valid_port(value):
    try:
        port = int(value)
    except ValueError:
        raise ValueError(f"{value} is not a valid integer.")

    if not (0 <= port <= 65535):
        raise ValueError(f"{port} is not a valid port number (0-65535).")
    return port



@dashboard_blueprint.get("/dashboard")
@login_required
def dashboard():
    # Récupérer l'utilisateur connecté (peut être None)
    current_user = get_current_user(request)
    return render_template("dashboard.html", user=current_user)


@dashboard_blueprint.post("/scan")
@login_required
def scan_form():
    # Vérifier que l'utilisateur est connecté
    current_user = get_current_user(request)
    if not current_user:
        return redirect(url_for("dashboard.dashboard"))

    # ... reste du code du scan