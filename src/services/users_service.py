import bcrypt
from models.users_model import *

class UsersService:
    def authenticate(self, username, password):
        if not username or not password:
            return None
        
        user = get_user_by_username(username)
        
        if user:
            if bcrypt.checkpw(password.encode("utf-8"), user.password.encode("utf-8")):
                return user
        return None
    
    def get_all_users(self):
        user = get_all_users_from_db()
        return user
    
    def register_user(self, user, editable=False):
        if not user["username"]:
            raise ValueError("Usuario vacío")
        
        if not user["password"]:
            raise ValueError("Contraseña vacía")
        
        if len(user["password"]) < 6:
            raise ValueError("Contraseña demasiado corta")
        
        hashed_password = bcrypt.hashpw(user["password"].encode("utf-8"), bcrypt.gensalt())
        user["password"] = hashed_password.decode("utf-8")
        
        if editable:
            return edit_user_from_db(user)
        return register_user_from_db(user)
    
    def get_last_user(self, user_id):
        return get_last_user_from_db(user_id)
    
    def delete_user(self, user_id):
        if not user_id:
            raise ValueError("Usuario no valido")
        return delete_user_from_db(user_id)
    
    def verify_password(self, password, user_data):
        if not password:
            raise ValueError("Contraseña vacía")
        
        if bcrypt.checkpw(password.encode("utf-8"), user_data["password"].encode("utf-8")):
            return True
        return False