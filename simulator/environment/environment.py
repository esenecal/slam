from simulator.environment.schema.rectangle_obstacle import RectangleObstacle


class Environment:
    """Environment, containing data on its size, agent location, and obstacles."""

    def __init__(
            self,
            env_width: int,
            env_height: int, 
            obstacles: set[RectangleObstacle] | None = None
    ) -> None:
        """Initialize an environment with an agent location, bounds, and obstacle set."""
        if obstacles == None:
            self.obstacles: set[RectangleObstacle] = set()
        else:
            self.obstacles = obstacles

        # origin is at the center
        self.left_bound = -env_width/2
        self.right_bound = env_width/2
        self.bottom_bound = -env_height / 2
        self.top_bound = env_height / 2