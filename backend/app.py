from flask import Flask, request, jsonify
from flask_cors import CORS
from db import get_connection
import bcrypt

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return "Student Task Manager Backend Running 🚀"


# ---------------- REGISTER ----------------
@app.route("/register", methods=["POST"])
def register():
    data = request.json

    try:
        conn = get_connection()
        cursor = conn.cursor()

        # hash password
        hashed_pw = bcrypt.hashpw(
            data["password"].encode("utf-8"),
            bcrypt.gensalt()
        )

        cursor.execute(
            "INSERT INTO users(name, email, password) VALUES (%s, %s, %s)",
            (data["name"], data["email"], hashed_pw)
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "User registered successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ---------------- LOGIN ----------------
@app.route("/login", methods=["POST"])
def login():
    data = request.json

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT id, name, email, password FROM users WHERE email=%s",
            (data["email"],)
        )

        user = cursor.fetchone()
        conn.close()

        # check hashed password
        if user and bcrypt.checkpw(
            data["password"].encode("utf-8"),
            user["password"].encode("utf-8")
        ):
            return jsonify({
                "id": user["id"],
                "name": user["name"],
                "email": user["email"]
            })

        return jsonify({"message": "Invalid email or password"}), 401

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------- ADD TASK ----------------
@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.json

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO tasks(title, description, user_id) VALUES (%s, %s, %s)",
            (data["title"], data["description"], data["user_id"])
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "Task added successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ---------------- VIEW TASKS ----------------
@app.route("/tasks/<int:user_id>", methods=["GET"])
def get_tasks(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM tasks WHERE user_id=%s", (user_id,))
        tasks = cursor.fetchall()
        conn.close()

        return jsonify(tasks)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------- UPDATE TASK ----------------
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.json

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE tasks SET status=%s WHERE id=%s",
            (data["status"], task_id)
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "Task updated successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ---------------- DELETE TASK ----------------
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM tasks WHERE id=%s", (task_id,))
        conn.commit()
        conn.close()

        return jsonify({"message": "Task deleted successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)
