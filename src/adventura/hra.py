from adventura.player import Player
from adventura.room import Room

class Hra:
    def __init__(self, player, rooms):
        self._player = player
        self._rooms = rooms

    @property
    def player(self):
        return self._player

    @classmethod
    def from_dict(cls, data):
        player = Player.from_dict(data['player'])
        rooms = {room["room_id"]: Room.from_dict(room) for room in data['rooms']}
        return cls(player, rooms)

    def active_room(self):
        return self._rooms.get(self._player.room_id, None)

    def game_over(self):
        room = self.active_room()
        return room.game_over if room else None
