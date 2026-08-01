class Service:
    def __init__(self, id, name, price, duration, is_active=1, is_service=1):
        self.id = id
        self.name = name
        self.price = price
        self.duration = duration
        self.is_active = is_active
        self.is_service = is_service

    @classmethod
    def from_row(cls, data):
        return cls(
            id=data["id"], 
            name=data["name"], 
            price=data["price"],
            duration=data["duration"],
            is_active=data["is_active"],
            is_service=data["is_service"])