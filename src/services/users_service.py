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
    
    def register_user(self, user, editable=False):
        if not user["username"]:
           raise ValueError("Usuario vacío")
         
        if not user["password"]:
            raise ValueError("Contraseña vacía.")
        
        if editable:
            return edit_user(user)
        return register_user(user)
    
    def get_last_user(self, user_id):
        return get_last_user(user_id)
    
    def delete_user(self, user_id):
        if not user_id:
            raise ValueError("Usuario no valido")
        return delete_user(user_id)