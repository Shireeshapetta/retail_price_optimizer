import joblib
from db.db_connection import get_connection

# ✅ Load trained model
model = joblib.load("price_model.pkl")

# 🔮 Prediction function
def predict_price(cost, competitor, demand):
    prediction = model.predict([[cost, competitor, demand]])
    return float(prediction[0])

# 💾 Save prediction to MySQL
def save_prediction(cost, competitor, demand, price):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO predictions (cost, competitor, demand, predicted_price)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (cost, competitor, demand, price))
    conn.commit()

    cursor.close()
    conn.close()