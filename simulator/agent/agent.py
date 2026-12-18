from simulator.agent.occupancy_grid.occupancy_grid import OccupancyGrid
from simulator.agent.schema.hit_belief import HitBelief
from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading
from simulator.schema.move import Move
from simulator.schema.sensor_reading import SensorReading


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
        self.env_width = env_width
        self.env_height = env_height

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

    def update_occupancy_line_reading(self, readings: list[SensorReading]) -> None:
        """Update the occupancy map for sensor readings consisting of lines (not sonar cones)."""
    
        hits: list[HitBelief] = []
        x = self.location_belief.x
        y = self.location_belief.y

        # First: construct the estimated hits from each sensor reading.
        for r in readings:
            hit_loc: Coords
            if r.direction.value == Cardinal.NORTH:
                hit_loc = Coords(x, y + r.R)
            elif r.direction.value == Cardinal.EAST:
                hit_loc = Coords(x + r.R, y)
            elif r.direction.value == Cardinal.SOUTH:
                hit_loc = Coords(x, y - r.R)
            elif r.direction.value == Cardinal.WEST:
                hit_loc = Coords(x - r.R, y)
            else:
                raise ValueError("Error: Cardinal direction not in sensor reading")
            hits.append(HitBelief(hit_loc, r.direction))

        # Iterate through the occupancy grid.
        cell_width = self.map.cell_width
        cell_height = self.map.cell_height

        env_top = self.env_height / 2
        env_left = -self.env_width / 2

        # remember, this goes from TOP DOWN, LEFT TO RIGHT.
        # Thus, those ranges at the far left would be in the negatives, and those at the far right would be in the positives.
        for y in range(len(self.map.grid)):
            for x in range(len(self.map.grid[y])):
                # calculate the nodes bounds based on cell height and width. This method, rather than saving bounds for each cell, was suggested by ChatGPT.
                top = env_top - (cell_height * y)
                bottom = top - cell_height
                left = env_left + (cell_width * x)
                right = left + cell_width

                # check all the hits
                for hit in hits:
                    if hit.direction.value == Cardinal.NORTH or hit.direction.value == Cardinal.SOUTH:
                        # Ensure that this node is even in the same x range.

                        # Check if the hit is within this square. If so, we update the probability of the Occupancy.
                        # Check if the square is passed through the hit beam, but not the hit itself. Update the prbability of empty.
                        # Otherwise, keep at 0. It is unknown.
                        pass

