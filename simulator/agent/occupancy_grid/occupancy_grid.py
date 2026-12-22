from typing import Any

from simulator.agent.occupancy_grid.occupancy_node import OccupancyNode


class OccupancyGrid:
    """Occupancy Grid."""
    grid: list[list[OccupancyNode]]

    def __init__(self, num_rows: int, num_cols: int, env_width: int, env_height: int) -> None:
        """Create an occupancy grid, initialized with 0 values in each node. Grid is initialized as grid[y][x].

        0 means that the occupancy of the cell is unknown. A negative value indicates a likelihood of emptiness, and a positive value indicates
        a likelihood of occupancy (Moravec and Elfes p.118).
        
        The concept to use a size and then resolution was from another simulator I worked on."""

        # https://www.geeksforgeeks.org/python/python-which-is-faster-to-initialize-lists/
        self.grid = [
            [OccupancyNode(0, 0, 0) for x in range(num_cols)] for y in range(num_rows)
        ]

        self.env_width = env_width
        self.env_height = env_height
        # got this idea from a previous sim I have worked on for work.
        self.cell_height = env_height / num_rows
        self.cell_width = env_width / num_cols

    def set_node(self, row: int, col: int, node: OccupancyNode) -> None:
        """Place an Occupancy node into the grid."""
        self.grid[row][col] = node

    def get_node(self, row: int, col: int) -> OccupancyNode:
        """Get a node"""
        return self.grid[row][col]