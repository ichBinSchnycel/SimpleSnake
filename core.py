from numpy.random import randint

from decorators import ensure_flag
from enviro import Map, Snake
from models import Vector, Pair, Field, Direction, Flag


class GameHead:
    def __init__(
            self,
            h: int,
            w: int,
            start: Vector = Vector(0, 0),
            snake_size: int = 1,
            food_quantity: int = 1,
    ) -> None:
        self._map = Map(h, w)
        self._snake: Snake = Snake()
        # first: number of the current amount of food, second: maximal food quantity
        self._food_quantity: Pair[int] = Pair(0, food_quantity)

        self._last_dir: Direction = Direction.RIGHT
        self._flag: Flag = Flag.IN_PROGRESS

        self._start_snake(start, snake_size)  # init snake on map
        self.update()  # update current state

    def _start_snake(self, start: Vector, snake_size: int) -> None:
        if snake_size < 0 or snake_size > len(self._map) - 2:
            raise ValueError("Snake size must be between 0 and {}".format(len(self._map) - 2))

        self._snake.increase_size(snake_size)

        padding: int = start.x - snake_size  # How much space from border to snake's tail
        vec = Vector(max(padding, 0), start.y)  # From where a snake should start

        for i in range(snake_size):
            self._set_snake_field(vec)

            if vec.x < start.x:
                vec += Direction.RIGHT.value

    @ensure_flag
    def move_snake(self, direction: Direction | None = None) -> None:
        if direction is not None:
            self._last_dir = direction

        vec = self._snake.head + self._last_dir.value
        match self._map[vec]:  # What is on the filed, the snake is heading to
            case Field.FOOD:
                self._snake.increase_size()
                self._modify_food_quantity(by=-1)
            case Field.EMPTY:
                ...  # Nothing happen
            case Field.SNAKE:
                if vec != self._snake.tail:
                    self._flag = Flag.LOSE
                    return
            case _:
                self._flag = Flag.LOSE
                return

        for tail_vec in self._snake.pop_surplus():
            if tail_vec not in self._snake:  # if the snake is stuck somewhere, it can't be dismissed
                self._map[tail_vec] = Field.EMPTY

        self._set_snake_field(vec)

    @ensure_flag
    def _set_snake_field(self, vec):
        self._snake.add(vec)
        self._map[vec] = Field.SNAKE

    @ensure_flag
    def _spawn_food_randomly(self) -> bool:
        # It gets the n-th field which is empty
        vec: Vector | None = self._map.find_nth(
            n=randint(1, len(self._map)),
            value=Field.EMPTY
        )

        if vec is not None:  # there is an outcome of any empty field left
            self._map[vec] = Field.FOOD
            self._modify_food_quantity(1)
            return True
        return False

    @ensure_flag
    def _modify_food_quantity(self, by: int) -> None:
        self._food_quantity = self._food_quantity.modify_first(by)

    @ensure_flag
    def update(self) -> None:
        if self._map.count(Field.SNAKE) == len(self._map):
            self._flag = Flag.WIN

        while self._food_quantity.first < self._food_quantity.second and self._food_quantity.first < self._map.count(
                Field.EMPTY):
            if not self._spawn_food_randomly():
                break

    @property
    def flag(self) -> Flag:
        return self._flag

    def __str__(self) -> str:
        return str(self._map)


if __name__ == "__main__":
    def pattern(game: GameHead, moves: list[Direction | None]):
        print(game)
        for move in moves:
            game.move_snake(move)
            game.update()
            print("")
            print(game)

            if game.flag != Flag.IN_PROGRESS:
                break

        match game.flag:
            case Flag.LOSE:
                print("Game over - You Lose!")
            case Flag.WIN:
                print("Game over - You Win!")
            case Flag.IN_PROGRESS:
                print("Game still in progress!")


    g = GameHead(
        5,
        5,
        snake_size=2,

    )

    pattern(
        g,
        [
            None,
            Direction.TOP,
            Direction.LEFT,
            Direction.BOTTOM
        ]
    )
