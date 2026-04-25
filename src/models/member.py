class Member:
    def __init__(self, id, name, lastname):
        self.id = id
        self.name = name
        self.lastname = lastname

    @classmethod
    def from_row(cls, data):
        return cls(id=data[0], username=data[1], role=data[2])