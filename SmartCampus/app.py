import os
import sqlite3
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-for-production")

# Local runs store data in ./data. Docker can override DB_PATH to /data/complaints.db.
DB_PATH = Path(os.environ.get("DB_PATH", "data/complaints.db"))
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

CATEGORIES = ["Infrastructure", "Hostel", "Canteen", "Cleanliness", "Internet", "Other"]
STATUSES = ["Pending", "In Progress", "Resolved"]


def get_db_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)


@app.route("/")
def index():
    with get_db_connection() as connection:
        complaints = connection.execute(
            "SELECT * FROM complaints ORDER BY id DESC"
        ).fetchall()
    return render_template(
        "index.html",
        complaints=complaints,
        categories=CATEGORIES,
        statuses=STATUSES
    )


@app.route("/complaints", methods=["POST"])
def add_complaint():
    student_name = request.form.get("student_name", "").strip()
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    category = request.form.get("category", "").strip()

    if not all([student_name, title, description, category]):
        flash("Please fill in every field.", "error")
    elif category not in CATEGORIES:
        flash("Please choose a valid category.", "error")
    elif len(student_name) > 80 or len(title) > 120 or len(description) > 1000:
        flash("One or more fields are too long.", "error")
    else:
        with get_db_connection() as connection:
            connection.execute(
                """INSERT INTO complaints
                   (student_name, title, description, category)
                   VALUES (?, ?, ?, ?)""",
                (student_name, title, description, category)
            )
        flash("Complaint submitted successfully.", "success")

    return redirect(url_for("index"))


@app.route("/complaints/<int:complaint_id>/status", methods=["POST"])
def update_status(complaint_id):
    status = request.form.get("status", "")
    if status not in STATUSES:
        flash("Invalid status selected.", "error")
    else:
        with get_db_connection() as connection:
            cursor = connection.execute(
                "UPDATE complaints SET status = ? WHERE id = ?",
                (status, complaint_id)
            )
        if cursor.rowcount:
            flash("Complaint status updated.", "success")
        else:
            flash("Complaint not found.", "error")
    return redirect(url_for("index"))


@app.route("/complaints/<int:complaint_id>/delete", methods=["POST"])
def delete_complaint(complaint_id):
    with get_db_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM complaints WHERE id = ?", (complaint_id,)
        )
    if cursor.rowcount:
        flash("Complaint deleted.", "success")
    else:
        flash("Complaint not found.", "error")
    return redirect(url_for("index"))


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)
