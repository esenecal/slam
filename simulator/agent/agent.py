from simulator.environment.schema.rectangle_obstacle import RectangleObstacle
from simulator.schema.coords import Coords
from simulator.schema.gaussian_probability_distribution import GaussianNoiseDistribution
from simulator.schema.heading import Cardinal, Heading
from simulator.schema.move import Move
from simulator.schema.sensor_reading import SensorReading


class Agent:
    location_belief: Coords
    speed: float

    def __init__(self, location_belief: Coords, speed: float, sensor_noise: GaussianNoiseDistribution) -> None:
        self.location_belief = location_belief
        self.speed = speed
        self.sensor_noise = sensor_noise

    def select_move(self) -> Move:
        """Return a move based on the agent's location.
        
        This is the planner."""

        return Move(self.speed, Heading(Cardinal.NORTH))
