from simulator.agent.occupancy_grid.occupancy_grid import OccupancyGrid
from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading
from simulator.schema.move import Move
from simulator.schema.sensor_reading import SensorReading


class Agent:
    location_belief: Coords
    speed: float

    def __init__(self, location_belief: Coords, speed: float, grid_y_num: int, grid_x_num: int) -> None:
        """Agent data.

        Attributes
        - location_belief: where the agent believes it is.
        - speed: the amount an agent moves per step.
        - sensor_noise
        - grid_y_num: number of indices in the y direction (the number of rows in the matrix)
        - grid_x_num: number of indices in the x direction (the number of columns in the matrix)
        """
        self.location_belief = location_belief
        self.speed = speed
        self.map = OccupancyGrid(grid_y_num, grid_x_num)

    def select_move(self) -> Move:
        """Return a move based on the agent's location.
        
        This is the planner."""

        return Move(self.speed, Heading(Cardinal.NORTH))
