from PyQt6.QtGui import QIcon, QColor

from services.members_service import MembersService
from utils.builders import fill_table, add_row_to_table

class MembersController:
    def __init__(self, view, on_sale_callback=None):
        self.view = view
        self.service = MembersService()
        self.on_sale_callback = on_sale_callback
        self.editable = False
        self.member_id = None
        self.change_service = None
        self.actions = [(QIcon("resource/edit.png"), self.handle_edit)]

        self.setup_connections()
        self.load_members()
        self.load_services()

    def setup_connections(self):
        self.view.member_fields["service"].currentIndexChanged.connect(self.show_price)
        self.view.member_fields["btn_register"].clicked.connect(self.register_member)
        self.view.member_fields["btn_cancel"].clicked.connect(self.cancel)
        self.view.search_fields["member_data"].returnPressed.connect(self.search_member)
        self.view.search_fields["btn_search"].clicked.connect(self.search_member)

    def check_data(self, data):
        if data is None:
            self.view.show_message("Error", "Ocurrió un error inesperado", "error")
            return False
        return True

    def load_services(self):
        services = self.service.get_all_services()
        combo = self.view.member_fields["service"]
        combo.clear()
        combo.addItem("----- Seleccionar Servicio -----")
        if self.check_data(services):
            for service in services:
                combo.addItem(service.name, service)

    def load_members(self):
        members_data = self.service.get_all_members()
        if self.check_data(members_data):
            data = []
            row_colors = []            
            for m in members_data:
                data.append([m.id, m.name, m.lastname, m.service, m.date_end, m.expiration])
                if m.expiration == "Vencido":
                    row_colors.append(QColor(200, 50, 50))
                else:
                    row_colors.append(None)

            fill_table(self.view.members_table, data, self.actions, row_colors)

    def show_price(self):
        if not self.view.member_fields["service"].currentData():
            self.view.member_fields["total"].setText("")
            return
        self.view.show_price(self.view.member_fields["service"].currentData().price)

    def handle_edit(self, row_index):
        table = self.view.members_table
        
        table.selectRow(row_index)

        self.member_id = table.item(row_index, 0).text()
        member_name = table.item(row_index, 1).text()
        member_lastname = table.item(row_index, 2).text()
        member_service = table.item(row_index, 3).text()

        self.view.member_fields["name"].setText(member_name)
        self.view.member_fields["lastname"].setText(member_lastname)

        index = self.view.member_fields["service"].findText(member_service)
        self.view.member_fields["service"].setCurrentIndex(index)
        self.change_service = index
        self.editable = True

    def edit_member(self, member):
        selected_items = self.view.members_table.selectedItems()
        if not selected_items:
            return
            
        row_index = selected_items[0].row()
        member_id = self.view.members_table.item(row_index, 0).text()

        action = self.view.type_edition()
        is_same_service = self.change_service == member["service_id"]
        
        if action == "edit":
            updated_member = self.service.edit_member(member_id, member, is_same_service)
            if self.check_data(updated_member): 
                self.view.show_message("Éxito", "Miembro Actualizado")
                self.view.update_row_data(row_index, updated_member)
                if self.on_sale_callback:
                    self.on_sale_callback()
        elif action == "new_sale":
            sale_id, member_id = self.service.register_membership(member, self.member_id, self.editable)
            if self.check_data(member_id):
                self.view.show_message("Éxito", "Membresia Registrada")
                updated_member = self.service.get_last_member(member_id)
                self.view.update_row_data(row_index, updated_member)
                if self.on_sale_callback:
                    self.on_sale_callback(sale_id)

        if action == "cancel":
            return
        self.editable = False
        self.member_id = None
        self.view.clean_member_fields()

    def register_member(self):
        try:
            member = {"name": self.view.member_fields["name"].text(),
                        "lastname": self.view.member_fields["lastname"].text(),
                        "service_id": self.view.member_fields["service"].currentData().id,
                        "price_service": self.view.member_fields["service"].currentData().price,
                        "duration_service": self.view.member_fields["service"].currentData().duration}
            if not self.editable:
                sale_id, member_id = self.service.register_membership(member)
                if self.check_data(member_id):
                    self.view.show_message("Éxito", "Miembro Registrado")
                    self.refresh_members_display(self.service.get_last_member(member_id))
                    if self.on_sale_callback:
                        self.on_sale_callback(sale_id)
                    self.view.clean_member_fields()
            else:
                self.edit_member(member)
        except:
            self.view.show_message("Error", "Datos faltantes o problemas con la conexión", "error")
    
    def refresh_members_display(self, last_member):
        add_row_to_table(self.view.members_table, 
                         [last_member.id, 
                          last_member.name, 
                          last_member.lastname, 
                          last_member.service, 
                          last_member.date_end, 
                          last_member.expiration],
                         self.view.members_table.rowCount(), 
                         self.actions)
    
    def cancel(self):
        self.editable = False
        self.member_id = None
        self.change_service = None
        self.view.clean_member_fields()
    
    def search_member(self):
        text = self.view.search_fields["member_data"].text()
        self.view.search_member(text)