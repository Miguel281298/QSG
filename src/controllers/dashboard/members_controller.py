from services.members_service import MembersService
from utils.builders import add_row_to_table

class MembersController:
    def __init__(self, view):
        self.view = view
        self.service = MembersService()
        
        self.setup_connections()
        self.load_members()
        self.load_services()
        
    def setup_connections(self):
        # self.view.search_fields["member_id"].returnPressed.connect(self.search_member)
        # self.view.search_fields["btn_search"].clicked.connect(self.search_member)
        pass
    
    def load_services(self):
        services = self.service.get_all_services()
        combo = self.view.member_fields["service"]

        combo.clear()
        combo.addItem("----- Seleccionar Servicio -----")

        for service in services:
            combo.addItem(service.name, service)
            
    def load_members(self):
        members_data = self.service.get_all_members()
        if members_data:
            table_rows = [[m.id, m.name, m.lastname, m.service, m.date_end, m.expiration] for m in members_data]
            from utils.builders import fill_table
            fill_table(self.view.members_table, table_rows, "resource/edit.png")