from models.products_model import *

class ProductsService:
    def get_all_products(self):
        products = get_all_products_from_db()
        if products is None:
            raise RuntimeError("No se pudieron cargar los productos")
        return products
    
    def get_all_services(self):
        services = get_all_services_from_db()
        if services is None:
            raise RuntimeError("No se pudieron cargar los servicios")
        return services
    
    def validations_item(self, item, editable=False):
        if not item:
            raise ValueError("Campos Vacios")
        
        if not item["name"]:
            raise ValueError("Nombre vacío")
        
        if not item["type"]:
            raise ValueError("No se ha seleccionado un tipo")

        if not item["price"]:
            raise ValueError("Precio vacío")
        
        try:
            item["price"] = float(item["price"])
        except:
            raise ValueError("Precio inválido")
        if item["price"] < 0:
            raise ValueError("El precio debe ser mayor a 0")
        
        if not item["quantity"]:
            raise ValueError("Stock vacío" if item["type"] == "Producto" else  "Vigencia vacía")
        try:
            item["quantity"] = int(item["quantity"])
        except:
            raise ValueError("Stock invalido" if item["type"] == "Producto" else  "Vigencia invalida")
        if item["quantity"] < 0:
            raise ValueError("Stock negativo" if item["type"] == "Producto" else  "Vigencia negativa")
        
        return self.register(item, editable)
    
    def register(self, item, editable=False):
        if item["type"] == "Producto":
            if editable:
                return edit_product_from_db(item)
            else:
                return register_product_from_db(item)
        elif item["type"] == "Servicio":
            if editable:
                return edit_service_from_db(item)
            else:
                return register_service_from_db(item)
    
    def get_last_product(self, product_id):
        return get_last_product_from_db(product_id)
    
    def get_last_service(self, service_id):
        return get_last_service_from_db(service_id)
    
    def get_row_index(self):
        return get_row_index_from_db()
    
    def update_product_status(self, product_id, new_status):
        return update_product_status_from_db(product_id, new_status)
    
    def update_service_status(self, product_id, new_status):
            return update_service_status_from_db(product_id, new_status)