from flask import Flask, render_template, jsonify
import sqlite3
import os

app = Flask(__name__)

DATABASE = os.path.join(os.path.dirname(__file__), "team.db")


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 0
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM members"
    ).fetchone()[0]

    if count == 0:
        members = [
            ("Alice Johnson", "Frontend Developer", 1),
            ("Bob Smith", "Backend Developer", 0),
            ("Charlie Brown", "UI/UX Designer", 1),
            ("Diana Wilson", "Project Manager", 1),
            ("Ethan Davis", "Data Analyst", 0),
            ("Fiona Miller", "QA Engineer", 1),
            ("George Taylor", "DevOps Engineer", 0)
        ]

        conn.executemany("""
            INSERT INTO members (name, role, available)
            VALUES (?, ?, ?)
        """, members)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/members", methods=["GET"])
def get_members():
    conn = get_db()

    members = conn.execute("""
        SELECT * FROM members
        ORDER BY id
    """).fetchall()

    conn.close()

    return jsonify([dict(member) for member in members])


@app.route("/members/<int:member_id>", methods=["PATCH"])
def update_member(member_id):
    data = __import__("flask").request.get_json(silent=True)

    if not isinstance(data, dict) or not isinstance(
        data.get("available"), bool
    ):
        return jsonify({"error": "Invalid availability value"}), 400

    conn = get_db()

    cursor = conn.execute("""
        UPDATE members
        SET available = ?
        WHERE id = ?
    """, (int(data["available"]), member_id))

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Team member not found"}), 404

    member = conn.execute("""
        SELECT * FROM members WHERE id = ?
    """, (member_id,)).fetchone()

    conn.close()

    return jsonify(dict(member))


init_db()


if __name__ == "__main__":
    app.run(debug=True)