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
        user = get_all_users()
        return user
    
    def register_user(self, user, editable=False):
        if not user["username"]:
            raise ValueError("Usuario vacío")
        
        if not user["password"]:
            raise ValueError("Contraseña vacía.")
        
        hashed_password = bcrypt.hashpw(user["password"].encode("utf-8"), bcrypt.gensalt())
        user["password"] = hashed_password.decode("utf-8")
        
        if editable:
            return edit_user(user)
        return register_user(user)
    
    def get_last_user(self, user_id):
        return get_last_user(user_id)
    
    def delete_user(self, user_id):
        if not user_id:
            raise ValueError("Usuario no valido")
        return delete_user(user_id)