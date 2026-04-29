class Product:
    def __init__(self, id, name, price, stock):
        self.id = id
        self.name = name
        self.price = price
        self.stock = stock
        
    @classmethod
    def from_row(cls, data):
        return cls(
            id=data["id"], 
            name=data["name"], 
            price=data["price"], 
            stock=data["stock"]
        )