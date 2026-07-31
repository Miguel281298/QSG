from models.sales_model import *
from models.members_model import get_remaining_days_from_db

class SalesService:
    def get_member_info(self, member_id):
        if not member_id:
            raise ValueError("Ingrese un ID")
        
        member_exists = get_member_by_id(member_id)
        
        if not member_exists:
            raise ValueError("Miembro inexistente")

        member = get_member_info_from_db(member_id)

        if not member:
            raise ValueError("El miembro no tiene membresía")

        return member

    def get_all_products(self):
        return get_all_products_from_db()

    def calculate_subtotal(self, price, quantity):
        if not price or quantity <= 0:
            return 0
        return price * quantity

    def pay_membership(self, member_id, service_name):
        days_remaining = self.get_remaining_days(member_id)
        return insert_membership_payment_from_db(member_id, service_name, days_remaining)
    
    def get_remaining_days(self, member_id):
        if not member_id:
            raise ValueError("Ingrese un ID")
        
        days_remaining = get_remaining_days_from_db(member_id)
            
        if days_remaining > 5:
            raise ValueError(
                f"La Membresia aún esta vigente."
                f"Límite máximo de anticipación: 5 días.")
        return days_remaining

    def pay_product(self, product_id, quantity):
        if not product_id:
            raise ValueError("Seleccione un producto")
        
        if quantity <= 0:
            raise ValueError("Cantidad inválida")
        
        return insert_product_sale_from_db(product_id, quantity)
    
    def get_all_sales(self):
        return get_all_sales_from_db()
    
    def get_last_sale(self, sale_id):
        return get_last_sale_from_db(sale_id)
    
    def get_sales(self, params, type_sale):
        return get_sales_from_db(params, type_sale)
    
    def process_cart_checkout(self, cart, cart_total):
        with get_connection() as conn:
            try:
                cursor = conn.cursor()
                sale_id = insert_sale_from_db(cursor, cart_total)
                for item in cart:
                    insert_cart_sale_from_db(cursor, sale_id, item)
                conn.commit()
            except Exception:
                conn.rollback()
                raise