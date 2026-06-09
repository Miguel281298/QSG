class User:
    def __init__(self, id, username, role=None, password=None):
        self.id = id
        self.username = username
        self.role = role
        self.password = password

    @classmethod
    def from_row(cls, data):
        return cls(
            id=data["id"], 
            username=data["username"], 
            role=data["role"],
            password=data["password"] if "password" in data.keys() else None
        )