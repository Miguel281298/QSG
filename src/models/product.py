class Product:
    def __init__(self, id, name, price, stock, is_active, is_service):
        self.id = id
        self.name = name
        self.price = price
        self.stock = stock
        self.is_active = is_active
        self.is_service = is_service
        
    @classmethod
    def from_row(cls, data):
        return cls(
            id=data["id"], 
            name=data["name"], 
            price=data["price"], 
            stock=data["stock"],
            is_active=data["is_active"],
            is_service=data["is_service"]
        )