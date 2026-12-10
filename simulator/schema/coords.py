from dataclasses import dataclass


@dataclass(frozen=True)
class Coords:
    x: float
    y: float

    def __repr__(self) -> str:
        return f"({self.x},{self.y})"

    # https://stackoverflow.com/questions/1227121/compare-object-instances-for-equality-by-their-attributes