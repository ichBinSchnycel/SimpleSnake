from typing import Iterator

from models import Vector, Pair, Field


class Map:
    def __init__(self, h: int, w: int):
        self._map: list[list[Field]] = [[Field.EMPTY for _ in range(h)] for _ in range(w)]
        self._size: Pair[int] = Pair(h, w)

    def __getitem__(self, index: Vector) -> Field:
        if not index >= 0 or not index < self._size:
            return Field.OUT_OF_BORDER
        return self._map[index.y][index.x]

    def __setitem__(self, index: Vector, value: Field):
        if not isinstance(value, Field):
            raise TypeError("Value must be Field instance, not {}".format(type(value)))
        if not index >= 0:
            raise TypeError("Index have to be made out of positive integers")
        self._map[index.y][index.x] = value

    def __iter__(self) -> Iterator[Pair[Vector, Field]]:
        for y in range(self._size.second):
            for x in range(self._size.first):
                vec = Vector(x, y)
                yield Pair(vec, self[vec])

    def __len__(self) -> int:
        return self._size.first * self._size.second

    def find_nth(self, n: int, value: Field) -> Vector | None:
        found = []

        for (vec, field) in self.__iter__():
            if field is value:
                found.append(vec)
                if len(found) == n:
                    return vec

        if len(found) == 0:
            return None
        return found[n % len(found)]

    def count(self, field: Field) -> int:
        counter = 0
        for _, f in self:
            if f == field:
                counter += 1
        return counter

    @property
    def shape(self) -> Pair[int]:
        return self._size

    def __str__(self) -> str:
        return '\n'.join((' '.join(map(lambda f: str(f.value), row))) for row in self._map[::-1])


class Snake:
    def __init__(self, *vectors):
        if not all(isinstance(vec, Vector) for vec in vectors):
            raise TypeError("Must be vectors")
        self._vectors: list[Vector] = list(vectors)
        self._size: int = len(self._vectors)

    def pop_surplus(self) -> list:
        popped = []
        while len(self._vectors) > self._size:
            popped.append(self._vectors.pop(0))
        return popped

    def add(self, vec: Vector) -> None:
        self._vectors.append(vec)

    def increase_size(self, value: int = 1) -> None:
        self._size += value

    def __contains__(self, item: Vector) -> bool:
        return item in self._vectors

    @property
    def tail(self) -> Vector:
        return self._vectors[0]

    @property
    def head(self) -> Vector:
        return self._vectors[-1]

    def __len__(self) -> int:
        return self._size


if __name__ == "__main__":
    map1 = Map(
        5,
        5
    )

    print(map1)
