from models.database import get_connection
from models.user import User

def get_user_by_credentials(username, password):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """SELECT * FROM users WHERE username = ? AND password = ? """
        cursor.execute(query, (username, password))
        row = cursor.fetchone()
        return User.from_row(row) if row else None
    
def get_user_by_username(username):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """SELECT * FROM users WHERE username = ? """
        cursor.execute(query, (username, ))
        row = cursor.fetchone()
        return User.from_row(row) if row else None

def get_all_users_from_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT id, username, role, password FROM users """
        cursor.execute(query, )
        rows = cursor.fetchall()
        return [User.from_row(row) for row in rows]

def register_user_from_db(user):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ INSERT INTO users (username, password) VALUES (?, ?) """
        cursor.execute(query, (user["username"], user["password"], ))
        user_id = cursor.lastrowid
        conn.commit()
        return user_id

def get_last_user_from_db(user_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ SELECT * FROM users WHERE id = ? """
        cursor.execute(query, (user_id, ))
        row = cursor.fetchone()
        return User.from_row(row) if row else None
    
def edit_user_from_db(user):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ UPDATE users SET username = ?, password = ? WHERE id = ? """
        cursor.execute(query, (user["username"], user["password"], user["id"]))
        conn.commit()
    return get_last_user_from_db(user["id"])

def delete_user_from_db(user_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """ DELETE FROM users WHERE id = ? """
        cursor.execute(query, (user_id, ))
        conn.commit()
        return True