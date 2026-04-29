class User:
    def __init__(self, id, username, role):
        self.id = id
        self.username = username
        self.role = role

    @classmethod
    def from_row(cls, data):
        return cls(
            id=data["id"], 
            username=data["username"], 
            role=data["role"]
        )