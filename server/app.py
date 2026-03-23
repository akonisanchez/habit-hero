import os

from flask import Flask
from dotenv import load_dotenv

from db import get_db_connection


load_dotenv()


app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-fallback-secret-key")


@app.route("/")
def home():
    return {"message": "Habit Hero backend is running."}


@app.route("/health")
def health_check():
    return {"status": "ok"}


@app.route("/test-db")
def test_db():
    conn = get_db_connection()
    conn.close()
    return {"message": "Database connection successful."}


if __name__ == "__main__":
    app.run(debug=True)