class Service:
    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price

    @classmethod
    def from_row(cls, data):
        return cls(id=data[0], name=data[1], price=data[2])