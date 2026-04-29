class Service:
    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price

    @classmethod
    def from_row(cls, data):
        return cls(
            id=data["id"], 
            name=data["name"], 
            price=data["price"]
        )