from flask import Flask
from app.routes.api import api


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = "library-development-secret-key"

    app.register_blueprint(api)

    @app.route("/")
    def home():
        return {
            "message": "Enterprise Smart Library Management Platform",
            "status": "running"
        }

    return app
