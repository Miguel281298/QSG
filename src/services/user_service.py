from models.user_model import get_user_by_credentials

class UserService:
    
    @staticmethod
    def authenticate(username, password):
        if not username or not password:
            return None

        user = get_user_by_credentials(username, password)

        if not user:
            return None
        return user