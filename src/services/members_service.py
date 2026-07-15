from models.members_model import *

class MembersService:
    def get_all_members(self):
        return get_all_members_from_db()
    
    def get_all_services(self):
        return get_all_services_from_db()
    
    def register_membership(self, member, editable=False):
        if not member:
            raise ValueError("Campos Vacios")
        
        if not member["name"]:
            raise ValueError("Nombre Vacio")
        
        if not member["lastname"]:
            raise ValueError("Apellido Vacio")
        
        if not member["service_id"]:
            raise ValueError("No se ha seleccionado un servicio")
        
        days_remaining = 0
        
        if editable:
            days_remaining = get_remaining_days_from_db(member["id"])
            
            if days_remaining > 5:
                raise ValueError(
                    f"La Membresia aún esta vigente."
                    f"Límite máximo de anticipación: 5 días.")
        
        sale_id, member_id = register_membership_from_db(member, editable, days_remaining)
        
        if not member_id:
            raise ValueError("Error al registrar membresía")
        
        return sale_id, member_id
    
    def get_last_member(self, member_id):
        if not member_id:
            raise ValueError("ID de miembro invalido")
        
        member = get_last_member_from_db(member_id)
        
        if not member:
            raise ValueError("Miembro no encontrado")
        return member
        
    def edit_member(self, member, is_same_service):
        if not member["id"]:
            raise ValueError("ID de miembro invalido")
        
        if not member["name"]:
            raise ValueError("Nombre Vacio")
        
        if not member["lastname"]:
            raise ValueError("Apellido Vacio")
        
        update_member = edit_member_from_db(member, is_same_service)
        
        if not update_member:
            raise ValueError("Error al editar miembro")
        
        return update_member