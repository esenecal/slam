from simulator.environment.schema.rectangle_obstacle import RectangleObstacle
from simulator.schema.coords import Coords


class Environment:
    """Environment, containing data on its size, agent location, and obstacles."""

    def __init__(
        self,
        env_width: int,
        env_height: int,
        agent_location: Coords,
        obstacles: set[RectangleObstacle],
    ) -> None:
        """Initialize an environment with an agent location, bounds, and obstacle set."""

        self.width = env_width
        self.height = env_height

        # origin is at the center
        self.left_bound = -env_width / 2
        self.right_bound = env_width / 2
        self.bottom_bound = -env_height / 2
        self.top_bound = env_height / 2

        self.agent_location = agent_location
        self.obstacles = obstacles
