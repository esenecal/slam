from dataclasses import dataclass
from typing import Any

from simulator.agent.occupancy_grid.occupancy_node import OccupancyNode


@dataclass
class OccupancyGrid:
    """Occupancy Grid."""
    grid: list[list[OccupancyNode]]

    def __init__(self, num_rows: int, num_cols: int) -> None:
        """Create an occupancy grid, initialized with 0 values in each node. Grid is initialized as grid[y][x].
        
        The concept to use a size and then resolution was from another simulator I worked on."""

        # https://www.geeksforgeeks.org/python/python-which-is-faster-to-initialize-lists/
        self.grid = [
            [OccupancyNode(0) for x in range(num_cols)] for y in range(num_rows)
        ]