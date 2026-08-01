class Expense:
    def __init__(self, id, name, total=None, date=None, is_active=None):
        self.id = id
        self.name = name
        self.total = total
        self.date = date
        self.is_active = is_active
        
    @classmethod
    def from_row(cls, data):
        return cls(
            id=data["id"] if "id" in data.keys() else None,
            name=data["name"] if "name" in data.keys() else None,
            total=data["total"] if "total" in data.keys() else None,
            date=data["date"] if "date" in data.keys() else None,
            is_active=data["is_active"] if "is_active" in data.keys() else None
        )