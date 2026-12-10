from dataclasses import dataclass

from simulator.environment.schema.rectangle_obstacle import RectangleObstacle


@dataclass(kw_only=True)
class EnvironmentConfig:
    """Environment data except for changing agent data."""
    bottom_bound: int
    top_bound: int
    left_bound: int
    right_bound: int
    obstacles: set[RectangleObstacle]
