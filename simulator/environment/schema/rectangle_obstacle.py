from simulator.schema.coords import Coords


class RectangleObstacle:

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