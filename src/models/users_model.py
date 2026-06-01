from models.database import get_connection
from models.user import User

def get_user_by_credentials(username, password):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """SELECT * FROM users WHERE username = ? AND password = ? """
        cursor.execute(query, (username, password))
        row = cursor.fetchone()

        return User.from_row(row) if row else None

def get_all_users():
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT * FROM users """
        cursor.execute(query, )
        rows = cursor.fetchall()
        return [User.from_row(row) for row in rows]