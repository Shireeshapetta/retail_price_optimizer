import pandas as pd

# Load dataset
df = pd.read_csv("../dataset/retail.csv")

print("Columns in dataset:", df.columns)

# Normalize column names
df.columns = [c.lower().strip() for c in df.columns]

# Rename VALUE → price
if "value" in df.columns:
    df.rename(columns={"value": "price"}, inplace=True)

# Keep only needed columns
keep_cols = []
if "year" in df.columns:
    keep_cols.append("year")
if "month" in df.columns:
    keep_cols.append("month")
if "price" in df.columns:
    keep_cols.append("price")

df = df[keep_cols]

# Drop missing values
df = df.dropna()

# Convert month names → numbers
month_map = {
    "January": 1, "February": 2, "March": 3,
    "April": 4, "May": 5, "June": 6,
    "July": 7, "August": 8, "September": 9,
    "October": 10, "November": 11, "December": 12
}

if df["month"].dtype == "object":
    df["month"] = df["month"].map(month_map)

# Drop rows if month conversion failed
df = df.dropna()

# Ensure correct types
df["year"] = df["year"].astype(int)
df["month"] = df["month"].astype(int)
df["price"] = df["price"].astype(float)

# Save clean dataset
df.to_csv("../dataset/clean_retail.csv", index=False)

print("\n✅ Final clean dataset ready!")
print(df.head())
print("\nShape:", df.shape)