from views.pages.admin.dialogs_view import DialogInput
from services.users_service import UsersService

MODE_PASSWORD = "password"
MODE_FILENAME = "filename"

class DialogController:
    def __init__(self, parent_view, mode, user_data=None, delete=False):
        self.mode = mode
        if self.mode == MODE_PASSWORD:
            user = "de Admin" if user_data["id"] == 1 and delete else "actual"
            self.view = DialogInput(parent_view, f"Contraseña {user}", "Ingrese la contraseña", is_password=True)
            self.user_data = user_data
        else:
            self.view = DialogInput(parent_view, "Nombre del archivo", "Nombre del archivo")
        self.service = UsersService()
        self.setup_connections()
        
    def setup_connections(self):
        self.view.btn_accept.clicked.connect(self.set_dialog_mode)

    def execute(self):
        return self.view.exec()
    
    def set_dialog_mode(self):
        if self.mode == MODE_PASSWORD:
            self.handle_confirm()
        else:
            if self.view.input.text().strip():
                self.view.accept()
            else:
                self.view.show_message("Error", "El nombre no puede estar vacío", "error")
    
    def handle_confirm(self):
        try:
            password = self.view.input.text()
            if self.service.verify_password(password, self.user_data):
                self.view.accept()
            else: 
                self.view.show_message("Error", "Contraseña incorrecta")
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except Exception:
            self.view.show_message("Error", "No se pudo confirmar la contraseña", "error")