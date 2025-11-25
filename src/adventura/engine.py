import json
import textwrap
from adventura.hra import Hra

class Engine:
    def __init__(self, hra, intro, outro):
        self._hra = hra
        self._intro = intro
        self._outro = outro

    @classmethod
    def from_dict(cls, data):
        hra = Hra.from_dict(data)
        return cls(hra, data['intro'], data['outro'])

    @classmethod
    def load_game(cls, json_path):
        with open(json_path, encoding='utf-8') as json_file:
            data = json.load(json_file)
            return Engine.from_dict(data)

    def intro(self):
        print(self._intro)
        input("Stlač ENTER na pokračovanie...")

    def game_over(self, msg):
        print("GAME OVER")
        print(msg)
        print(self._outro)

    def describe(self):
        room = self._hra.active_room()
        if room:
            print(f"Nachádzaš sa: {room.label}")
            print(textwrap.fill(room.desc, width=70))
            print(f"Môžeš ísť: {', '.join(room.exits)}")
        else:
            print("Aktuálna miestnosť nie je dostupná.")

    def action(self):
        try:
            commands = input("Čo chceš urobiť?: ").split()
            verb = commands[0]
            noun = commands[1] if len(commands) > 1 else None

            if verb == "help":
                print()
                print("!!!!!!!!!!!! HELP !!!!!!!!!!!!!!!!!!!!")
                print("Pre ukončenie hry napíš exit")
                print("Z miestnosti sa vieš presunúť príkazom go a smer, napríklad go vychod.")
                print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
            elif verb == "exit":
                return True
            elif verb == "go":
                room = self._hra.active_room()
                if room and noun:
                    exit = room.exit(noun)
                    if exit:
                        new_room_id = exit['room_id']
                        self._hra.player.room_id = new_room_id
                    else:
                        print(f"Neexistuje východ '{noun}' z tejto miestnosti.")
                else:
                    print("Neplatný smer alebo aktívna miestnosť neexistuje.")
        except KeyboardInterrupt:
            return True
        except Exception:
            print()
            print("!!!!!!!!!!!! CHYBA !!!!!!!!!!!!!!!!!!!!")
            print("Nerozumiem príkazu. Ak si nevieš dať rady napíš help")
            print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        return False

    def play(self):
        self.intro()
        while True:
            self.describe()
            game_over_msg = self._hra.game_over()
            if game_over_msg:
                self.game_over(game_over_msg)
                break
            should_quit = self.action()
            if should_quit:
                self.game_over("Vzdal si to skôr ako si stihol nájsť poklad!")
                break
