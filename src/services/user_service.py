from models.user_model import get_user_by_credentials

class UserService:
    def authenticate(username, password):
        if not username or not password:
            return None
        try: 
            user = get_user_by_credentials(username, password)
            return user
        except Exception as e:
            raise RuntimeError(f"Error en la conexión con la base de datos: {e}")