class Product:
    def __init__(self, id, name, price, stock):
        self.id = id
        self.name = name
        self.price = price
        self.stock = stock
        
    @classmethod
    def from_row(cls, data):
        return cls(id=data[0], name=data[1], price=data[2], stock=data[3])