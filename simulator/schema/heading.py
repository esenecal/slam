from dataclasses import dataclass
from enum import Enum


class Cardinal(Enum):
    NORTH = 0
    EAST = 90
    SOUTH = 180
    WEST = 270


@dataclass
class Heading:
    value: Cardinal
