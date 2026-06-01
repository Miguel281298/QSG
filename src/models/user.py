class User:
    def __init__(self, id, username, password, role):
        self.id = id
        self.username = username
        self.password = password
        self.role = role

    @classmethod
    def from_row(cls, data):
        return cls(
            id=data["id"], 
            username=data["username"], 
            password=data["password"],
            role=data["role"]
        )