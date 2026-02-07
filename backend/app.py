from flask import Flask, request, jsonify
from flask_cors import CORS
from db import get_connection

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

        cursor.execute(
            "INSERT INTO users(name, email, password) VALUES (%s, %s, %s)",
            (data["name"], data["email"], data["password"])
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
            "SELECT id, name, email FROM users WHERE email=%s AND password=%s",
            (data["email"], data["password"])
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            return jsonify(user)
        else:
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


# ---------------- UPDATE TASK STATUS ----------------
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
