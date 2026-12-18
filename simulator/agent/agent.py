from simulator.agent.occupancy_grid.occupancy_grid import OccupancyGrid
from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading
from simulator.schema.move import Move


class Agent:
    location_belief: Coords
    speed: float

    def __init__(
        self,
        location_belief: Coords,
        speed: float,
        grid_y_num: int,
        grid_x_num: int,
        env_width: int,
        env_height: int,
    ) -> None:
        """Agent data.

        Attributes
        - location_belief: where the agent believes it is.
        - speed: the amount an agent moves per step.
        - sensor_noise
        - grid_y_num: number of indices in the y direction (the number of rows in the matrix)
        - grid_x_num: number of indices in the x direction (the number of columns in the matrix)
        - env_length: the length of the environment, which the agent is told.
        - env_height: the height of the environment, which the agent is told.
        """
        self.location_belief = location_belief
        self.speed = speed
        # Create an occupancy grid.
        self.map = OccupancyGrid(grid_y_num, grid_x_num, env_width, env_height)

    def select_move(self) -> Move:
        """Return a move based on the agent's location.

        This is the planner."""

        return Move(self.speed, Heading(Cardinal.EAST))

    def update_location_belief(self, move: Move) -> None:
        """Update the location belief. Similar to the move_agent function, but takes in the perfect move planned by select_move, and adds no noise."""

        # get previous agent location.
        prev = self.location_belief
    
        dist = move.distance
    
        # Depending on direction, return the new coordinate.
        # round the result to 5 decimal places. This is to ensure some sort of accuracy but also
        # discourage floating point errors.
        match move.direction.value:
            case Cardinal.NORTH:
                new = Coords(prev.x, round(prev.y + dist, 5))
            case Cardinal.EAST:
                new = Coords(round(prev.x + dist, 5), prev.y)
            case Cardinal.SOUTH:
                new = Coords(prev.x, round(prev.y - dist, 5))
            case Cardinal.EAST:
                new = Coords(round(prev.x - dist, 5), prev.y)
            case _:
                raise ValueError("Cardinal direction not in move.")
    
        # Update
        self.location_belief = new
