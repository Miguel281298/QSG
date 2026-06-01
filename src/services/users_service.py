from models.users_model import *

class UsersService:
    def authenticate(username, password):
        if not username or not password:
            return None
        try: 
            user = get_user_by_credentials(username, password)
            return user
        except Exception as e:
            raise RuntimeError(f"Error en la conexión con la base de datos: {e}")
    
    def get_all_users(self):
        user = get_all_users()
        return user