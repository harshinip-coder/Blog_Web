import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Secret key for sessions and forms
    SECRET_KEY = os.environ.get("SECRET_KEY") or "my_super_secret_key"

    # SQLite database
    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + os.path.join(BASE_DIR, "instance", "blog.db")
    )

    # Disable modification tracking
    SQLALCHEMY_TRACK_MODIFICATIONS = False