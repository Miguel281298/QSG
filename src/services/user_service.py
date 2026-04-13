from models.database import get_connection
from models.user_model import User

class UserService:
    # @staticmethod
    def authenticate(username, password):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            query = "SELECT id, username, role FROM users WHERE username = ? AND password = ?"
            cursor.execute(query, (username, password))
            row = cursor.fetchone()
            
            if row:
                return User.from_row(row)
            return None
        finally:
            conn.close()