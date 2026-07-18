class Sale:
    def __init__(self, concept, quantity, price, subtotal, date=None, hour=None, type_sale=None):
        self.concept = concept
        self.quantity = quantity
        self.price = price
        self.subtotal = subtotal
        self.date = date
        self.hour = hour
        self.type_sale = type_sale
        
    @classmethod
    def from_row(cls, data):
        return cls(
            concept=data["concept"], 
            quantity=data["quantity"], 
            price=data["price"], 
            subtotal=data["subtotal"],
            date=data["date"] if "date" in data.keys() else None,
            hour=data["hour"] if "hour" in data.keys() else None,
            type_sale=data["type_sale"] if "type_sale" in data.keys() else None,
        )