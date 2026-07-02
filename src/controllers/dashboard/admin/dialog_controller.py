from views.pages.admin.dialogs_view import DialogConfirmation
from services.users_service import UsersService

class DialogController:
    def __init__(self, parent_view, user_data, delete=False):
        user = "de Admin" if user_data["id"] == 1 and delete else "actual"
        self.view = DialogConfirmation(parent_view, user)
        self.service = UsersService()
        self.user_data = user_data
        self.setup_connections()
        
    def setup_connections(self):
        self.view.btn_confirm.clicked.connect(self.handle_confirm)

    def execute(self):
        return self.view.exec()
    
    def handle_confirm(self):
        try:
            password = self.view.password.text()
            if self.service.verify_password(password, self.user_data):
                self.view.accept()
            else: 
                self.view.show_message("Error", "Contraseña incorrecta")
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except Exception:
            self.view.show_message("Error", "No se pudo confirmar la contraseña", "error")