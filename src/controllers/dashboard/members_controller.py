from PyQt6.QtGui import QIcon, QColor
from PyQt6.QtCore import Qt

from services.members_service import MembersService
from utils.builders import fill_table, add_row_to_table
from utils.resources import resource_path

class MembersController:
    def __init__(self, view, on_sale_cb=None, on_sale_history=None):
        self.view = view
        self.service = MembersService()
        self.on_sale_cb = on_sale_cb
        self.on_sale_history = on_sale_history
        self.editable = False
        self.id = None
        self.change_service = None
        self.edit_icon = QIcon(str(resource_path("edit.png")))
        self.hide_icon = QIcon(str(resource_path("hide.png")))
        self.show_icon = QIcon(str(resource_path("show.png")))
        self.hidden_keys = ["status", "service_active"]

        self.setup_connections()
        self.load_services()
        self.load_table()
        
    def load_table(self):
        self.load_members()
        self.search_member()

    def setup_connections(self):
        self.view.member_fields["service"].currentIndexChanged.connect(self.show_price)
        self.view.member_fields["btn_register"].clicked.connect(self.register_member)
        self.view.member_fields["btn_cancel"].clicked.connect(self.cancel)
        self.view.search_fields["member_data"].returnPressed.connect(self.search_member)
        self.view.search_fields["btn_search"].clicked.connect(self.search_member)
        self.view.search_fields["show_inactive"].clicked.connect(self.search_member)

    def load_services(self):
        try:
            services = self.service.get_all_services()
            combo = self.view.member_fields["service"]
            combo.clear()
            combo.addItem("------- Seleccionar Servicio -------")
            for service in services:
                combo.addItem(service.name, service)
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los servicios", "error")

    def load_members(self):
        try:
            members_data = self.service.get_all_members()
            data = []
            row_colors = []
            status_icons = {
                1: self.hide_icon,
                0: self.show_icon
            }
            self.actions = [(self.edit_icon, self.handle_edit), (status_icons, self.handle_hide)]
            for m in members_data:
                data.append([m.is_active, m.service_active, m.id, m.name, m.lastname, m.service, m.date_end, m.expiration])
                if m.expiration == "Vencido":
                    row_colors.append(QColor(200, 50, 50))
                else:
                    row_colors.append(None)
            fill_table(self.view.members_table, data, self.actions, row_colors, hidden_keys=self.hidden_keys)
        except Exception:
            self.view.show_message("Error", "No se pudieron cargar los miembros", "error")

    def show_price(self):
        try:
            service = self.view.member_fields["service"].currentData()
            if not service:
                self.view.member_fields["total"].setText("")
                return
            self.view.show_price(service.price)
        except Exception:
            self.view.member_fields["total"].setText("")

    def register_member(self):
        try:
            name = self.view.member_fields["name"].text()
            lastname = self.view.member_fields["lastname"].text()
            service_data = self.view.member_fields["service"].currentData() if self.view.member_fields["service"].currentIndex() != 0 else None
            
            member = {
                "name": name, 
                "lastname": lastname, 
                "service_id": service_data.id if service_data else None,
                "price_service": service_data.price if service_data else None,
                "duration_service": service_data.duration if service_data else None
            }
            
            if not self.editable:
                sale_id, member = self.service.register_membership(member)
                self.view.show_message("Éxito", "Miembro Registrado")
                self.refresh_members_display(member)
                if self.on_sale_cb:
                    self.on_sale_cb(sale_id)
                self.view.clean_member_fields()
            else:
                self.edit_member(member)
        except ValueError as e:
            self.view.show_message("Datos Invalidos", str(e), "error")
        except:
            self.view.show_message("Error", "Ocurrio un error al procesar registro", "error")
    
    def handle_edit(self, row_index):
        try:
            table = self.view.members_table
            table.selectRow(row_index)
            
            self.service_active = table.item(row_index, 0).data(Qt.ItemDataRole.UserRole)["service_active"]
            
            member_name = table.item(row_index, 1).text()
            member_lastname = table.item(row_index, 2).text()
            member_service = table.item(row_index, 3).text()

            self.view.member_fields["name"].setText(member_name)
            self.view.member_fields["lastname"].setText(member_lastname)
            
            if not self.service_active:
                index = 0
            else: 
                index = self.view.member_fields["service"].findText(member_service)
            self.view.member_fields["service"].setCurrentIndex(index)
            self.change_service = index
            self.editable = True
            self.view.edition_mode()
        except Exception:
            self.view.show_message("Error", "Error al cargar los datos del miembro", "error")

    def edit_member(self, member):
        try:
            selected_items = self.view.members_table.selectedItems()
            if not selected_items:
                return
            
            action = self.view.type_edition()
            if action == "cancel":
                return
                
            row_index = selected_items[0].row()
            member["id"] = self.view.members_table.item(row_index, 0).text()
            is_same_service = self.change_service == member["service_id"]
            
            if action == "edit":
                updated_member = self.service.edit_member(member, is_same_service)
                self.view.show_message("Éxito", "Miembro Actualizado")
                self.view.update_row_data(row_index, updated_member)
                if self.on_sale_cb:
                    self.on_sale_cb()
            
            elif action == "new_sale":
                sale_id, updated_member = self.service.register_membership(member, editable=True)
                self.view.show_message("Éxito", "Membresia Registrada")
                self.view.update_row_data(row_index, updated_member)
                if self.on_sale_cb:
                    self.on_sale_cb(sale_id)
                if self.on_sale_history:
                    self.on_sale_history()

            self.editable = False
            self.view.registration_mode()
            self.view.clean_member_fields()
        
        except ValueError as e:
            self.view.show_message("Error", str(e), "error")
        except Exception:
            self.view.show_message("Error", "Error al editar el miembro", "error")
            
    def handle_hide(self, row_index):
        try:
            item = self.view.members_table.item(row_index, 0)
            if not item:
                raise ValueError("Fila vacia o no seleccionada")
            
            item_data = item.data(Qt.ItemDataRole.UserRole)
            member_id = item.text()
            
            new_status = 0 if item_data["status"] == 1 else 1
            success = self.service.update_member_status(member_id, new_status)
            
            if success:
                item_data["status"] = new_status
                item.setData(Qt.ItemDataRole.UserRole, item_data)
                
                status_icons = {
                    1: self.hide_icon,
                    0: self.show_icon
                }
                new_icon = status_icons[new_status]
                last_col = self.view.members_table.columnCount() - 1
                
                btn = self.view.members_table.cellWidget(row_index, last_col)
                if btn:
                    btn.setIcon(new_icon)
                
                msg = "Miembro Ocultado" if new_status == 0 else "Miembro Activado"
                self.view.show_message("Informacion", msg)
                self.search_member()
        except Exception as e:
                self.view.show_message("Error", str(e), "error")
    
    def refresh_members_display(self, last_member):
        try:
            add_row_to_table(
                self.view.members_table, 
                [last_member.is_active,
                last_member.service_active, 
                last_member.id,
                last_member.name, 
                last_member.lastname, 
                last_member.service, 
                last_member.date_end, 
                last_member.expiration],
                self.view.members_table.rowCount(), 
                self.actions,
                hidden_keys=self.hidden_keys)
        except Exception:
            self.load_members()
    
    def cancel(self):
        self.editable = False
        self.change_service = None
        self.view.registration_mode()
        self.view.clean_member_fields()
    
    def search_member(self):
        text = self.view.search_fields["member_data"].text()
        show_all = self.view.search_fields["show_inactive"].isChecked()
        self.view.search_member(text, show_all)