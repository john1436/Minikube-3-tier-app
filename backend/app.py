import os
from flask import Flask, request, jsonify
import psycopg2
import traceback

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")
DB_PORT = os.getenv("DB_PORT", "5432")

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        port=DB_PORT
    )

@app.route("/add", methods=["POST"])
def add_name():
    try:
        data = request.get_json()
        name = data["name"]

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO people (name) VALUES (%s)", (name,))
        conn.commit()
        cur.close()
        conn.close()

        return jsonify({"message": "Name added successfully"}), 201
    except Exception as e:
        print("ERROR in /add:", e)
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

@app.route("/list", methods=["GET"])
def list_names():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, name FROM people")
        rows = cur.fetchall()
        cur.close()
        conn.close()

        result = [{"id": r[0], "name": r[1]} for r in rows]
        return jsonify(result)
    except Exception as e:
        print("ERROR in /list:", e)
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

@app.route("/")
def home():
    return "Backend is working!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

