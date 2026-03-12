from flask import Flask

from src.routes.auth import auth_blueprint
from src.routes.auth import register_page
from src.routes.auth import post_register

def create_app():
    app = Flask(__name__)
    app.register_blueprint(auth_blueprint)

    return app