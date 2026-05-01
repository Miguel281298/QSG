from models.members_model import *

class MembersService:
    def get_all_members(self):
        return get_all_members()
    
    def get_all_services(self):
        return get_all_services()
    
    def register_member(self, member):
        if not member:
            return False
        return register_member(member)
    
    def get_last_member(self, member_id):
        return get_last_member(member_id)