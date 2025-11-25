class Player:
    def __init__(self, start_room_id):
        self._room_id = start_room_id

    @property
    def room_id(self):
        return self._room_id

    @room_id.setter
    def room_id(self, value):
        self._room_id = value

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
