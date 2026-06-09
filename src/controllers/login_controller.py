from services.users_service import UsersService
from views.login_view import LoginWindow

class LoginController:
    def __init__(self, app_controller):
        self.app = app_controller
        self.view = LoginWindow()
        self.service = UsersService()
        self.setup_connections()
        
    def setup_connections(self):
        self.view.password_input.returnPressed.connect(self.handle_login)
        self.view.user_input.returnPressed.connect(self.handle_login)
        self.view.login_button.clicked.connect(self.handle_login)
            
    def handle_login(self):
        try:
            username = self.view.user_input.text()
            password = self.view.password_input.text()
            
            if not username:
                self.view.show_message("Error", "Usuario vacío", "warning")
                return
            
            if not password:
                self.view.show_message("Error", "Contraseña vacía", "warning")
                return

            user = self.service.authenticate(username, password)

            if user:
                self.app.login_success(user)
            else:
                self.view.show_message("Error", "Credenciales incorrectas", "warning")
                
        except RuntimeError as e:
            self.view.show_message("Error de Servidor", str(e), "warning")
        except Exception as e:
            self.view.show_message("Error", f"Ocurrió un error inesperado: {e}", "warning")