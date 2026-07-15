from models.products_model import *

class ProductsService:
    def get_all_products(self):
        products = get_all_products_from_db()
        if products is None:
            raise RuntimeError("No se pudieron cargar los productos")
        return products
    
    def register_product(self, product, editable=False):
        if not product:
            raise ValueError("Campos Vacios")
        
        if not product["name"]:
            raise ValueError("Nombre vacío")
        
        if not product["type"]:
            raise ValueError("No se ha seleccionado un tipo")

        if not product["price"]:
            raise ValueError("Precio vacío")
        
        try:
            product["price"] = float(product["price"])
        except:
            raise ValueError("Precio inválido")
        if product["price"] < 0:
            raise ValueError("El precio debe ser mayor a 0")
        
        if not product["stock"]:
            raise ValueError("Stock vacío")
        try:
            product["stock"] = int(product["stock"])
        except:
            raise ValueError("Stock inválido")
        if product["stock"] < 0:
            raise ValueError("Stock negativo")
        
        if editable:
            return edit_product_from_db(product)
        return register_product_from_db(product)
    
    def get_last_product(self, product_id):
        return get_last_product_from_db(product_id)
    
    def update_product_status(self, product_id, new_status):
        return update_product_status_from_db(product_id, new_status)