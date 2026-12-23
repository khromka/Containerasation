
import os

from flask import Flask, jsonify
import psycopg2
from psycopg2.extras import RealDictCursor


app = Flask(__name__)


def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "database"),
        database=os.getenv("DB_NAME", "users_db"),
        user=os.getenv("DB_USER", "admin"),
        password=os.getenv("DB_PASSWORD", "secret123"),
        port=os.getenv("DB_PORT", "5432")
    )


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "backend"
    })


@app.route("/api/users", methods=["GET"])
def get_users():
    try:
        connection = get_db_connection()

        cursor = connection.cursor(cursor_factory=RealDictCursor)

        cursor.execute("SELECT id, name, email FROM users ORDER BY id")

        users = cursor.fetchall()

        cursor.close()
        connection.close()

        return jsonify(users)

    except Exception as error:
        app.logger.exception("Database error")

        return jsonify({
            "error": "Unable to retrieve users"
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
