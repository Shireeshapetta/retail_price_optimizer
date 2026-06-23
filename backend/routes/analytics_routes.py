from flask import Blueprint, jsonify
from db.db_connection import get_connection

analytics_bp = Blueprint("analytics", __name__)

@analytics_bp.route("/", methods=["GET"])
def analytics():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM predictions")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT AVG(predicted_price - cost) FROM predictions")
    avg_profit = cursor.fetchone()[0] or 0

    cursor.execute("SELECT MAX(predicted_price - cost) FROM predictions")
    best_margin = cursor.fetchone()[0] or 0

    cursor.close()
    conn.close()

    return jsonify({
        "total": total,
        "avg_profit": avg_profit,
        "best_margin": best_margin
    })