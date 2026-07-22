from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass, replace
from enum import Enum
from typing import Generic

from typing_extensions import TypeVar

_T = TypeVar('_T')
_S = TypeVar('_S', default=_T)


@dataclass(frozen=True)
class Vector:
    x: int
    y: int

    def __add__(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y)

    def __iadd__(self, other: Vector):
        return replace(self, x=self.x + other.x, y=self.y + other.y)

    def __sub__(self, other: Vector) -> Vector:
        return Vector(self.x - other.x, self.y - other.y)

    def __lt__(self, other: Vector | int | Pair[int]) -> bool:
        if isinstance(other, Vector):
            return self.x < other.x and self.y < other.y
        elif isinstance(other, int) or isinstance(other, float):
            return self.x < other and self.y < other
        elif isinstance(other, Pair):
            return self.x < other.first and self.y < other.second
        raise TypeError()

    def __ge__(self, other: Vector | int | Pair[int]) -> bool:
        if isinstance(other, Vector):
            return self.x >= other.x and self.y >= other.y
        elif isinstance(other, int) or isinstance(other, float):
            return self.x >= other and self.y >= other
        elif isinstance(other, Pair):
            return self.x >= other.first and self.y >= other.second
        raise TypeError()

    def __mul__(self, other: Vector | int) -> Vector:
        if isinstance(other, int) or isinstance(other, float):
            return Vector(self.x * other, self.y * other)
        elif isinstance(other, Vector):
            return Vector(self.x * other.x, self.y * other.y)
        else:
            raise TypeError()


@dataclass(frozen=True)
class Pair(Generic[_T, _S]):
    first: _T
    second: _S

    def __iter__(self) -> Iterator[_T | _S]:
        yield self.first
        yield self.second

    def modify_first(self, by: _T) -> Pair:
        return replace(self, first=self.first + by, second=self.second)


class Field(Enum):
    OUT_OF_BORDER = -1
    EMPTY = 0
    FOOD = 1
    SNAKE = 2


class Direction(Enum):
    TOP = Vector(0, 1)
    RIGHT = Vector(1, 0)
    BOTTOM = Vector(0, -1)
    LEFT = Vector(-1, 0)


class Flag(Enum):
    LOSE = -1
    IN_PROGRESS = 0
    WIN = 1
