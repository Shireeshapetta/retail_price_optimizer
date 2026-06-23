from db.mysql import get_connection
from flask_jwt_extended import create_access_token

# Register User
def register_user(username, password):
    db = get_connection()
    cur = db.cursor()

    cur.execute(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (username, password),
    )
    db.commit()
    cur.close()
    db.close()

    return {"msg": "User registered successfully"}


# Login User
def login_user(username, password):
    db = get_connection()
    cur = db.cursor(dictionary=True)

    cur.execute(
        "SELECT * FROM users WHERE username=%s AND password=%s",
        (username, password),
    )
    user = cur.fetchone()

    cur.close()
    db.close()

    if user:
        token = create_access_token(identity=username)
        return {"token": token}

    return {"msg": "Invalid credentials"}, 401