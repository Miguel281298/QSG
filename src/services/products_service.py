from models.products_model import *

class ProductsService:
    def get_all_products(self):
        return get_all_products()
    
    def register_product(self, product, id=None, editable=False):
        if not product:
            return False
        return register_product(product, id, editable)
    
    def get_last_product(self, product_id):
        return get_last_product(product_id)
    
    def edit_member(self, id, product):
        return edit_product(id, product)