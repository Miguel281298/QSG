from .database import get_connection

def authenticate_user(username, password):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        query = "SELECT id, username, role FROM users WHERE username = ? AND password = ?"
        cursor.execute(query, (username, password))
        user = cursor.fetchone()

        if user:
            return {"id": user[0], "username": user[1], "role": user[2]}
        return None

    finally:
        connection.close()