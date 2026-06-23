import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Load processed dataset
df = pd.read_csv("processed_data.csv")

print("Data loaded successfully!")

# Features (inputs)
X = df[["cost", "competitor_price", "demand"]]

# Target (output)
y = df["price"]

# Train model
model = LinearRegression()
model.fit(X, y)

print("Model trained successfully!")

# Save model
joblib.dump(model, "price_model.pkl")

print("Model saved as price_model.pkl")