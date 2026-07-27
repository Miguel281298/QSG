class Expense:
    def __init__(self, name, total=None, date=None, is_active=None):
        self.name = name
        self.total = total
        self.date = date
        self.is_active = is_active
        
    @classmethod
    def from_row(cls, data):
        return cls(
            name=data["name"], 
            total=data["total"] if "total" in data.keys() else None,
            date=data["date"] if "total" in data.keys() else None,
            is_active=data["is_active"] if "is_active" in data.keys() else None
        )