import os
from flask import Flask, render_template
from app.routes.api import api


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.getenv(
        "SECRET_KEY", "change-this-secret-before-production"
    )

    app.register_blueprint(api)

    @app.route("/")
    def home():
        return render_template("index.html")

    return app
