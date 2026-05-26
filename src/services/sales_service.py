from models.sales_model import *

class SalesService:
    def get_member_info(self, member_id):
        if not member_id:
            raise ValueError("Ingrese un ID")
        
        member_exists = get_member_by_id(member_id)
        
        if not member_exists:
            raise ValueError("Miembro inexistente")

        member = get_member_info(member_id)

        if not member:
            raise ValueError("El miembro no tiene membresía")

        return member

    def get_all_products(self):
        return get_all_products()

    def calculate_subtotal(self, price, quantity):
        if not price or quantity <= 0:
            return 0
        return price * quantity

    def pay_membership(self, member_id, service_name):
        if not member_id:
            raise ValueError("Ingrese un ID")
        return insert_membership_payment(member_id, service_name)

    def pay_product(self, product_id, quantity):
        if not product_id:
            raise ValueError("Seleccione un producto")
        
        if quantity <= 0:
            raise ValueError("Cantidad inválida")
        
        return insert_product_sale(product_id, quantity)
    
    def get_all_sales(self):
        return get_all_sales()
    
    def get_last_sale(self, sale_id):
        return get_last_sale(sale_id)