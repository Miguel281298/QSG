from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt

from services.users_service import UsersService
from utils.builders import fill_table, add_row_to_table

class UsersController:
    def __init__(self, view):
        self.view = view
        self.service = UsersService()
        self.editable = False
        self.actions = [(QIcon("resource/edit.png"), self.handle_edit), (QIcon("resource/hide.png"), self.delete_user)]

        self.setup_connections()
        self.load_users()

    def setup_connections(self):
        self.view.user_fields["btn_register"].clicked.connect(self.register_user)
        self.view.user_fields["btn_cancel"].clicked.connect(self.cancel)

    def load_users(self):
        try:
            users_data = self.service.get_all_users()
            data = [[u.id, u.username, u.role.capitalize(), u.password] for u in users_data]
            fill_table(self.view.users_table, data, self.actions, row_colors=None, has_hidden=True)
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
                user_id = self.service.register_user(user)
                self.view.show_message("Éxito", "Usuario Registrado")
                new_user = self.service.get_last_user(user_id)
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
            table.selectRow(row_index)

            self.id = table.item(row_index, 0).text()
            username = table.item(row_index, 1).text()
            password = table.item(row_index, 2).text()

            self.view.user_fields["username"].setText(username)
            self.view.user_fields["password"].setText(password)
            self.editable = True
        except Exception:
            self.view.show_message("Error", "Problemas al obtener los datos del usuario", "error")

    def edit_user(self, user):
        try:
            selected_items = self.view.users_table.selectedItems()
            if not selected_items:
                return
                
            row_index = selected_items[0].row()
            user["id"] = self.view.users_table.item(row_index, 0).text()

            action = self.view.confirm_action()
            
            if action:
                updated_user = self.service.register_user(user, self.editable)
                self.view.update_row_data(row_index, updated_user)
                self.view.show_message("Éxito", "Usuario Actualizado")
                self.view.clean_user_fields()
                
        except ValueError as e:
            self.view.show_message("Validacion", str(e), "error")
        except Exception as e:
            self.view.show_message("Error", f"No se pudo editar el usuario {str(e)}", "error")
            
    def delete_user(self, row_index):
        if not self.view.confirm_action():
            return
        
        try:
            item = self.view.users_table.item(row_index, 0)
            if not item:
                raise ValueError("Fila vacia o no seleccionada")
            
            user = item.data(Qt.ItemDataRole.UserRole)
            if user["id"] == 1:
                self.view.show_message("Informacion", "Este usuario no puede ser eliminado")
                return
            
            success = self.service.delete_user(user["id"])
            
            if success:
                self.view.show_message("Informacion", "Usuario Eliminado")
                self.load_users()
            else:
                self.view.show_message("Error", "No se pudo eliminar el usuario", "error")
        except Exception:
            self.view.show_message("Error", "Ocurrio un error inesperado", "error")
    
    def refresh_users_display(self, last_user):
        add_row_to_table(self.view.users_table,
                         [last_user.id,
                          last_user.username,
                          last_user.password,
                          last_user.role.capitalize()],
                         self.view.users_table.rowCount(),
                         self.actions,
                         has_hidden=True)
    
    def cancel(self):
        self.editable = False
        self.id = None
        self.view.clean_user_fields()