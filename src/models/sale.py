class Product:
    def __init__(self, concept, quantity, price, subtotal):
        self.concept = concept
        self.quantity = quantity
        self.price = price
        self.subtotal = subtotal
        
    @classmethod
    def from_row(cls, data):
        return cls(concept=data[0], quantity=data[1], price=data[2], subtotal=data[3])