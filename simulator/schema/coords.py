from dataclasses import dataclass


@dataclass
class Coords:
    x: float
    y: float

    def __repr__(self) -> str:
        return f"({self.x}, {self.y})"