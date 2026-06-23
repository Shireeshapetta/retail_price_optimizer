from flask import Blueprint, request, jsonify
from services.ml_service import predict_price, save_prediction
from services.ollama_service import explain_price
predict_bp = Blueprint("predict", __name__)
@predict_bp.route("/", methods=["POST"])
def predict():
    data = request.json

    cost = float(data['cost'])
    competitor = float(data['competitor'])
    demand = float(data['demand'])

    # ML prediction
    price = predict_price(cost, competitor, demand)

    # 💾 SAVE TO DATABASE
    save_prediction(cost, competitor, demand, price)

    # AI explanation
    explanation = explain_price(cost, competitor, demand, price)

    return jsonify({
        "optimal_price": price,
        "explanation": explanation
    })