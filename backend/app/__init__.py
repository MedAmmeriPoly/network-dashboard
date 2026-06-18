import os

from dotenv import load_dotenv
from flask import Flask
from flask_cors import CORS

load_dotenv()


def create_app():
    """Crée et configure l'application Flask (pattern application factory)."""
    app = Flask(__name__)

    # Sécurité : on n'autorise que l'origine du dashboard à appeler l'API,
    # pas n'importe quel site web (configurable via la variable d'env).
    allowed_origin = os.environ.get("ALLOWED_ORIGIN", "http://localhost:5173")
    CORS(app, origins=[allowed_origin])

    # Enregistrement des routes de l'API sous le préfixe /api
    from .routes import api_bp
    app.register_blueprint(api_bp, url_prefix="/api")

    return app
