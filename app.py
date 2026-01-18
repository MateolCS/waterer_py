from flask import Flask

from flask import session
from dotenv import load_dotenv
from db import db
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

from auth import auth_bp
from plants import plants_bp

app.register_blueprint(auth_bp)
app.register_blueprint(plants_bp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
