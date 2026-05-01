from services.members_service import MembersService
from utils.builders import fill_table, add_row_to_table

class MembersController:
    def __init__(self, view, on_sale_callback=None):
        self.view = view
        self.service = MembersService()
        self.on_sale_callback = on_sale_callback
        
        self.setup_connections()
        self.load_members()
        self.load_services()
        
    def setup_connections(self):
        self.view.member_fields["service"].currentIndexChanged.connect(self.show_price)
        self.view.member_fields["btn_register"].clicked.connect(self.register_member)
        # self.view.search_fields["member_id"].returnPressed.connect(self.search_member)
        # self.view.search_fields["btn_search"].clicked.connect(self.search_member)
    
    def check_data(self, data):
        if data is None:
            self.view.show_message("Error", "Ocurrió un error inesperado")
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
            table_rows = [[m.id, m.name, m.lastname, m.service, m.date_end, m.expiration] for m in members_data]
            fill_table(self.view.members_table, table_rows, "resource/edit.png")
        
    def show_price(self):
        if not self.view.member_fields["service"].currentData():
            self.view.member_fields["total"].setText("")
            return
        self.view.show_price(self.view.member_fields["service"].currentData().price)
        
    def refresh_members_display(self, last_member):
        add_row_to_table(self.view.members_table, 
                         [last_member.id, 
                          last_member.name, 
                          last_member.lastname, 
                          last_member.service, 
                          last_member.date_end, 
                          last_member.expiration],
                         "finale", "resource/edit.png")
            
    def register_member(self):
        try:
            member = {"name": self.view.member_fields["name"].text(),
                    "lastname": self.view.member_fields["lastname"].text(),
                    "service_id": self.view.member_fields["service"].currentData().id,
                    "price_service": self.view.member_fields["service"].currentData().price,
                    "duration_service": self.view.member_fields["service"].currentData().duration}
            sale_id, member_id = self.service.register_member(member)
            if self.check_data(member_id):
                self.view.show_message("Éxito", "Miembro registrado")
                self.refresh_members_display(self.service.get_last_member(member_id))
                if self.on_sale_callback:
                    self.on_sale_callback(sale_id)
                
                self.view.clean_member_fields()
                self.view.member_fields["service"].setCurrentIndex(0)
        except:
            self.view.show_message("Error", "Datos faltantes")
            