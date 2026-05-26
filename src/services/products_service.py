from models.products_model import *

class ProductsService:
    def get_all_products(self):
        return get_all_products()
    
    def register_product(self, product, id=None, editable=False):
        
        try:
            product["price"] = float(product["price"])
        except:
            raise ValueError("Precio inválido")

        if product["price"] < 0:
            raise ValueError("El precio debe ser mayor a 0")

        try:
            product["stock"] = int(product["stock"])
        except:
            raise ValueError("Stock inválido")

        if product["stock"] < 0:
            raise ValueError("Stock negativo")
        
        if editable:
            return edit_product(id, product)
        return register_product(product)
    
    def get_last_product(self, product_id):
        return get_last_product(product_id)
    
    def update_product_status(self, product_id, new_status):
        return update_product_status(product_id, new_status)