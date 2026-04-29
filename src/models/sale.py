class Sale:
    def __init__(self, concept, quantity, price, subtotal):
        self.concept = concept
        self.quantity = quantity
        self.price = price
        self.subtotal = subtotal
        
    @classmethod
    def from_row(cls, data):
        return cls(
            concept=data["concept"], 
            quantity=data["quantity"], 
            price=data["price"], 
            subtotal=data["subtotal"]
        )