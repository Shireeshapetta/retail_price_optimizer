from flask import Blueprint, request, jsonify
from services.ollama_service import explain_price

llm_bp = Blueprint("llm", __name__)

@llm_bp.route("/explain", methods=["POST"])
def explain():
    try:
        data = request.json

        explanation = explain_price(
            data["cost"],
            data["competitor"],
            data["demand"],
            data["predicted_price"]
        )

        return jsonify({"explanation": explanation})

    except Exception as e:
        return jsonify({"error": str(e)}), 500