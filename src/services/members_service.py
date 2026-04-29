from models.members_model import *

class MembersService:
    def get_all_members(self):
        return get_all_members()
    
    def get_all_services(self):
        return get_all_services()