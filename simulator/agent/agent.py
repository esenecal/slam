import numpy as np

from simulator.agent.occupancy_grid.occupancy_grid import OccupancyGrid
from simulator.agent.occupancy_grid.occupancy_node import OccupancyNode
from simulator.agent.probability_functions import (
    probability_empty,
    probability_occupied,
)
from simulator.agent.util import angle_of_line_and_axis
from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading
from simulator.schema.move import Move
from simulator.schema.sensor_reading import SensorReading
from simulator.schema.sonar_config import SonarConfig
from simulator.util import dist_between_points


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
        sonar_config: SonarConfig,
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

        # Sensor configuration
        self.sonar_config = sonar_config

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

    def update_occupancy(self, reading: SensorReading) -> None:
        """Update the occupancy map for a sensor reading according to method described by Moravec and Elfes, section 3."""

        # position of sonar center. Defined as the agent believed location.
        s = self.location_belief

        # the sum of all occupancy probabilities for normalization.
        sum_occ: float = 0
        # Contains all the occupied probabilities for this reading.
        occ_k_grid: list[list[float]] = [
            [0 for x in range(len(self.map.grid[y]))] for y in range(len(self.map.grid))
        ]

        for y in range(len(self.map.grid)):
            for x in range(len(self.map.grid[y])):
                # point. The center of each node.
                # calculates the x and y values of the center of each node.
                # the x + .5 is basically saying, get us to the leftmost bound of this node, then half the cell width.
                p_x = (-self.map.env_width / 2) + (self.map.cell_width * (x + 0.5))
                p_y = (-self.map.env_height / 2) + (self.map.cell_height * (y + 0.5))
                p = Coords(p_x, p_y)
                # delta is the distance from p to s.
                delta = dist_between_points(p, s)
                # calculate theta.
                theta = angle_of_line_and_axis(s, p, reading.direction)

                # calculate the empty probability of this node.
                emp_k: float = probability_empty(
                    delta=delta,
                    R=reading.R,
                    R_min=self.sonar_config.range_min,
                    epsilon=self.sonar_config.sonar_deviation,
                    theta=theta,
                    omega=self.sonar_config.beam_aperture,
                )
                # calculate the occupied probability of this node.
                occ_k = probability_occupied(
                    delta=delta,
                    R=reading.R,
                    epsilon=self.sonar_config.sonar_deviation,
                    theta=theta,
                    omega=self.sonar_config.beam_aperture,
                )

                current = self.map.get_node(y, x)
                # Superposition of empty areas (p.119)
                current.emp = current.emp + emp_k - current.emp * emp_k

                # Superposition of occupied areas (p.119)
                # Cancel--for areas that have a likelihood of being empty, reduce the probability that they are occupied.
                occ_k_grid[y][x] = occ_k * (1-current.emp)

                # Add to sum of all occupancy probabilities for this reading for normalization.
                sum_occ += occ_k
                
        for y in range(len(self.map.grid)):
            for x in range(len(self.map.grid[y])):
                node = self.map.grid[y][x]
                
                # Normalize.
                if sum_occ == 0:
                    # This element must also be 0, so... keep it.
                    occ_k_grid[y][x] = 0
                else:
                    occ_k_grid[y][x] = occ_k_grid[y][x] / sum_occ
                # Enhance occupied values.
                node.occ = node.occ + occ_k_grid[y][x] - node.occ * occ_k_grid[y][x]

                new_node: OccupancyNode
                # set final occupation value and replace the node.

                # convert np values to float if needed.
                if isinstance(node.occ, np.float64):
                    node.occ = node.occ.item()
                if isinstance(node.emp, np.float64):
                    node.emp = node.emp.item()
                
                if node.occ >= node.emp:
                    new_node = OccupancyNode(node.occ, node.emp, node.occ)
                else:
                    # otherwise, occ < emp_probability
                    new_node = OccupancyNode(-node.emp, node.emp, node.occ)

                self.map.set_node(y, x, new_node)
