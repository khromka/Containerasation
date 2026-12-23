
import os
import time

import psycopg2
from flask import Flask, jsonify

# Створення Flask-застосунку
app = Flask(__name__)

# Отримання налаштувань бази даних
DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "users_db")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "password")
DB_PORT = os.getenv("DB_PORT", "5432")


# Функція підключення до PostgreSQL
def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )


# Створення таблиці та початкового користувача
def init_db():

    for attempt in range(10):
        try:
            with get_connection() as conn:
                with conn.cursor() as cursor:

                    cursor.execute("""
                        CREATE TABLE IF NOT EXISTS users (
                            id SERIAL PRIMARY KEY,
                            name VARCHAR(100) NOT NULL,
                            email VARCHAR(150) NOT NULL
                        );
                    """)

                    cursor.execute("""
                        INSERT INTO users (name, email)
                        SELECT 'Ivan', 'ivan@example.com'
                        WHERE NOT EXISTS (
                            SELECT 1 FROM users
                            WHERE email = 'ivan@example.com'
                        );
                    """)

            print("Database initialized successfully")
            return

        except psycopg2.OperationalError:
            print("Waiting for database...")
            time.sleep(3)

    raise RuntimeError("Could not connect to database")


# Головна сторінка
@app.route("/")
def home():
    return jsonify({
        "message": "Flask Web Service is running"
    })


# Отримання списку користувачів
@app.route("/users", methods=["GET"])
def get_users():

    with get_connection() as conn:
        with conn.cursor() as cursor:

            cursor.execute(
                "SELECT id, name, email FROM users ORDER BY id"
            )

            users = cursor.fetchall()

    result = []

    for user in users:
        result.append({
            "id": user[0],
            "name": user[1],
            "email": user[2]
        })

    return jsonify(result)


# Запуск застосунку
if __name__ == "__main__":
    init_db()

    app.run(
        host="0.0.0.0",
        port=5000
    )
