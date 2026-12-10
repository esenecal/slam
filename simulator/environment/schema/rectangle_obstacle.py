from dataclasses import dataclass

from simulator.schema.coords import Coords


class RectangleObstacle:
    lower_left: Coords
    upper_right: Coords
    upper_left: Coords
    lower_right: Coords

    def __init__(self, lower_left: Coords, upper_right: Coords) -> None:
        """Initialize a rectangular object defined by two points.

        (a, b): lower left.
        (c, d): upper right.

        From here, we can get the other two points of the rectangle:
        Upper left: (a, d)
        Lower right: (c, b)
        """

        self.lower_left: Coords = lower_left
        self.upper_right: Coords = upper_right
        self.upper_left: Coords = Coords(self.lower_left.x, self.upper_right.y)
        self.lower_right: Coords = Coords(self.upper_right.x, self.lower_left.y)

    # https://stackoverflow.com/questions/1227121/compare-object-instances-for-equality-by-their-attributes

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, RectangleObstacle):
            return NotImplemented

        return (
            self.lower_left == value.lower_left
            and self.upper_right == value.upper_right
            and self.upper_left == value.upper_left
            and self.lower_right == value.lower_right
        )

    def __hash__(self) -> int:
        return hash(
            (self.lower_right, self.upper_right, self.upper_left, self.lower_right)
        )

    def __repr__(self) -> str:
        return f"RO({self.lower_left},{self.upper_left},{self.upper_right},{self.lower_right})"
