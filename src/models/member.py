class Member:
    def __init__(self, id=None, name=None, lastname=None, service=None, price=None, date_end=None, expiration=None, is_active=1, service_active=1):
        self.id = id
        self.name = name
        self.lastname = lastname
        self.service = service
        self.price = price
        self.date_end = date_end
        self.expiration = expiration
        self.is_active = is_active
        self.service_active = service_active

    @classmethod
    def from_row(cls, data):
        return cls(
            id=data["id"] if "id" in data.keys() else None,
            name=data["name"] if "name" in data.keys() else None,
            lastname=data["lastname"] if "lastname" in data.keys() else None,
            service=data["service"] if "service" in data.keys() else None,
            price=data["price"] if "price" in data.keys() else None,
            date_end=data["date_end"] if "date_end" in data.keys() else None,
            expiration=data["expiration"] if "expiration" in data.keys() else None,
            is_active=data["is_active"] if "is_active" in data.keys() else 1,
            service_active=data["service_active"] if "service_active" in data.keys() else 1
        )