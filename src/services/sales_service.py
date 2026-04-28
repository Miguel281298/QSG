from models.sales_model import *

class SalesService:
    def find_member(self, member_id):
        if not member_id:
            return None
        return get_member_by_id(member_id)
    
    def get_member_info(self, member_id):
        if not member_id:
            return None
        return get_member_info(member_id)

    def get_all_products(self):
        return get_all_products()

    def calculate_total(self, price, quantity):
        if not price or quantity <= 0:
            return 0
        return price * quantity

    def pay_membership(self, member_id, service_name):
        if not member_id:
            return False
        return insert_membership_payment(member_id, service_name)

    def pay_product(self, product_id, quantity):
        if not product_id or quantity <= 0:
            return False
        return insert_product_sale(product_id, quantity)
    
    def get_all_sales(self):
        return get_all_sales()
    
    def get_last_sale_membership(self):
        return get_last_membership()
    
    def get_last_sale_product(self):
        return get_last_product()