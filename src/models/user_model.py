from models.database import get_connection
from models.user import User

def get_user_by_credentials(username, password):
    conn = get_connection()
    
    try:
        cursor = conn.cursor()
        query = """SELECT id, username, role FROM users WHERE username = ? AND password = ? """
        cursor.execute(query, (username, password))
        row = cursor.fetchone()

        if row:
            return User.from_row(row)
        
        return None

    except Exception as e:
        print(f"Error en la consulta: {e}")
        return None

    finally:
        conn.close()