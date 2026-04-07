from models.user_model import login_user

def authenticate(username, password):
    user = login_user(username, password)
    
    if user:
        return {"success": True, "role": user[2]}
    
    return {"success": False, "message": "Usuario o contraseña incorrectos"}