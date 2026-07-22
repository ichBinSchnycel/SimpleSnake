import time

import keyboard

from core import GameHead
from models import Direction, Flag


class SimpleGameEnv:
    def __init__(self, game: GameHead):
        self._game = game
        self._tick = lambda: time.sleep(1)

    def loop(self) -> None:
        print(self._game)

        while self._game.flag == Flag.IN_PROGRESS:
            current_dir: Direction | None = None

            if keyboard.is_pressed('w'):
                current_dir = Direction.TOP
            if keyboard.is_pressed('s'):
                current_dir = Direction.BOTTOM
            if keyboard.is_pressed('a'):
                current_dir = Direction.LEFT
            if keyboard.is_pressed('d'):
                current_dir = Direction.RIGHT

            self._game.move_snake(current_dir)
            self._game.update()
            print("")
            print(self._game)
            self._tick()

        match self._game.flag:
            case Flag.WIN:
                print("Congratulations! You won!")
            case Flag.LOSE:
                print("Sorry, you lose!")


if __name__ == "__main__":
    head = GameHead(5, 5)
    g = SimpleGameEnv(head)

    g.loop()
