import pandas as pd

df = pd.read_csv("retail_data.csv")

print("Columns:", df.columns)

# Rename Sales → price
df = df.rename(columns={
    "Sales": "price"
})

# 🔥 Create demand manually (since Quantity is missing)
df["demand"] = 1   # assume each row = 1 unit sold

# Create features
df["cost"] = df["price"] * 0.7
df["competitor_price"] = df["price"] * 1.1

# Select required columns
df_final = df[["cost", "competitor_price", "demand", "price"]]

# Save processed dataset
df_final.to_csv("processed_data.csv", index=False)

print("✅ Dataset processed successfully!")