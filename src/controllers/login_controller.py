from services.user_service import UserService
from views.login_view import LoginWindow

class LoginController:
    def __init__(self, app_controller):
        self.app = app_controller
        self.view = LoginWindow()
        self.view.password_input.returnPressed.connect(self.handle_login)
        self.view.login_button.clicked.connect(self.handle_login)
    
    # def show(self):
    #     self.view.show()
            
    # def handle_login(self):
    #     username = self.view.user_input.text()
    #     password = self.view.password_input.text()

    #     if not username or not password:
    #         self.view.show_notification("Error", "Campos vacíos", "warning")
    #         return

    #     user = authenticate_user(username, password)

    #     if user:
    #         self.app.login_success(user)
    #     else:
    #         self.view.show_notification("Error", "Usuario o contraseña incorrectos", "warning")
            
    def handle_login(self):
        username = self.view.user_input.text()
        password = self.view.password_input.text()

        # Validación básica en el controlador
        if not username or not password:
            self.view.show_notification("Error", "Campos vacíos", "warning")
            return

        # Llamada al servicio
        user = UserService.authenticate(username, password)

        if user:
            # Aquí 'user' es ahora una instancia de la clase User
            self.app.login_success(user)
        else:
            self.view.show_notification("Error", "Credenciales incorrectas", "warning")