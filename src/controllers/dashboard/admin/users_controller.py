from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt

from controllers.dashboard.admin.dialog_controller import DialogController
from services.users_service import UsersService
from utils.builders import fill_table, add_row_to_table
from utils.resources import resource_path

class UsersController:
    def __init__(self, view):
        self.view = view
        self.service = UsersService()
        self.editable = False
        self.hidden_keys = ["id", "password"]
        self.actions = [(QIcon(str(resource_path("edit.png"))), self.handle_edit),
                        (QIcon(str(resource_path("hide.png"))), self.delete_user)]
        
        self.setup_connections()
        self.load_users()

    def setup_connections(self):
        self.view.user_fields["btn_register"].clicked.connect(self.register_user)
        self.view.user_fields["btn_cancel"].clicked.connect(self.cancel)

    def load_users(self):
        try:
            users_data = self.service.get_all_users()
            data = [[u.id, u.password, u.username, u.role.capitalize()] for u in users_data]
            fill_table(self.view.users_table, data, self.actions, hidden_keys=self.hidden_keys)
            self.admin_data = self.view.users_table.item(0, 0).data(Qt.ItemDataRole.UserRole)
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los usuarios", "error")

    def register_user(self):
        try:
            username = self.view.user_fields["username"].text().strip()
            password = self.view.user_fields["password"].text().strip()
            confirm = self.view.user_fields["confirm"].text().strip()
            
            if password != confirm:
                self.view.show_message("Invalido", "Las contraseñas no coinciden")
                return
            
            user = {"username": username, "password": password}
            
            if not self.editable:
                new_user = self.service.register_user(user)
                self.view.show_message("Éxito", "Usuario Registrado")
                self.refresh_users_display(new_user)
                self.view.clean_user_fields()
            else:
                self.edit_user(user)
        
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except Exception:
            self.view.show_message("Error", "Problemas con la conexión", "error")
            
    def handle_edit(self, row_index):
        try:
            table = self.view.users_table
            user_data = table.item(row_index, 0).data(Qt.ItemDataRole.UserRole)
            
            dialog_controller = DialogController(self.view, mode='password', user_data=user_data)
            if dialog_controller.execute():
                table.selectRow(row_index)

                self.id = user_data["id"]
                username = table.item(row_index, 0).text()

                self.view.user_fields["username"].setText(username)
                self.editable = True
                self.view.edition_mode()
        except Exception:
            self.view.show_message("Error", "Problemas al obtener los datos del usuario", "error")

    def edit_user(self, user):
        try:
            selected_items = self.view.users_table.selectedItems()
            if not selected_items:
                return
            
            row_index = selected_items[0].row()
            user["id"] = self.id

            action = self.view.confirm_action()
            
            if action:
                updated_user = self.service.register_user(user, self.editable)
                self.view.update_row_data(row_index, updated_user)
                self.view.users_table.item(row_index, 0).setData(Qt.ItemDataRole.UserRole,
                                                            {self.hidden_keys[0]: updated_user.id, 
                                                             self.hidden_keys[1]: updated_user.password})
                self.view.show_message("Éxito", "Usuario Actualizado")
                self.view.registration_mode()
                self.cancel()
                
        except ValueError as e:
            self.view.show_message("Validacion", str(e), "error")
        except Exception as e:
            self.view.show_message("Error", f"No se pudo editar el usuario {str(e)}", "error")
            
    def delete_user(self, row_index):
        try:
            item = self.view.users_table.item(row_index, 0)
            if not item:
                raise ValueError("Fila vacia o no seleccionada")
            
            user_id = item.data(Qt.ItemDataRole.UserRole)["id"]
            if user_id == 1:
                self.view.show_message("Informacion", "Este usuario no puede ser eliminado")
                return
            
            dialog_controller = DialogController(self.view, mode='password', user_data=self.admin_data, delete=True)
            if dialog_controller.execute():
                if not self.view.confirm_action():
                    return
                
                success = self.service.delete_user(user_id)
                if success:
                    self.view.show_message("Informacion", "Usuario Eliminado")
                    self.editable = False
                    self.load_users()
                else:
                    self.view.show_message("Error", "No se pudo eliminar el usuario", "error")
        except Exception:
            self.view.show_message("Error", "Ocurrio un error inesperado", "error")
    
    def refresh_users_display(self, last_user):
        add_row_to_table(self.view.users_table,
                         [last_user.id,
                          last_user.password,
                          last_user.username,
                          last_user.role.capitalize()],
                         self.view.users_table.rowCount(),
                         self.actions,
                         hidden_keys=self.hidden_keys)
    
    def cancel(self):
        self.editable = False
        self.id = None
        self.view.registration_mode()
        self.view.clean_user_fields()