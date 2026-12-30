import os
from flask import Flask
from dotenv import load_dotenv
from .extensions import db

def create_app():
    load_dotenv()

    app = Flask(__name__)
    
    app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///expenses.db"
    db.init_app(app)

    with app.app_context():

        from . import models

        db.create_all()


    @app.route("/")
    def home():
        return "Home"

    return app