from models.members_model import *

class MembersService:
    def get_all_members(self):
        return get_all_members()
    
    def get_all_services(self):
        return get_all_services()
    
    def register_membership(self, member, id=None, editable=False):
        if not member:
            return False
        return register_membership(member, id, editable)
    
    def get_last_member(self, member_id):
        return get_last_member(member_id)
    
    def edit_member(self, id, member, is_same_service):
        return edit_member(id, member, is_same_service)