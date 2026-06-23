from flask import Blueprint, jsonify
from db.db_connection import get_connection

history_bp = Blueprint("history", __name__)

@history_bp.route("/", methods=["GET"])
def get_history():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM predictions ORDER BY id DESC")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)