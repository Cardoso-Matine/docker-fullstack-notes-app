from flask import Flask, request, jsonify
import mysql.connector
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def get_db_connection():
    return mysql.connector.connect(
        host="db",
        user="root",
        password="root",
        database="notes_db"
    )

@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM notes")
    notes = cursor.fetchall()

    conn.close()
    return jsonify(notes)


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.json

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes (title, content) VALUES (%s,%s)",
        (data["title"], data["content"])
    )

    conn.commit()
    conn.close()

    return {"message": "note created"}


@app.route("/notes/<int:id>", methods=["DELETE"])
def delete_note(id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM notes WHERE id=%s", (id,))

    conn.commit()
    conn.close()

    return {"message": "note deleted"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)