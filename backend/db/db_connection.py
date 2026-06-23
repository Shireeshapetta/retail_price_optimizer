import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="siri1409",
        database="retail_db"
    )

# ✅ Test block
if __name__ == "__main__":
    conn = get_connection()
    print("✅ Database connected!")