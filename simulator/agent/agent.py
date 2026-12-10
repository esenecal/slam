from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading
from simulator.schema.move import Move


class Agent:
    location_belief: Coords
    speed: float

    def __init__(self, location_belief: Coords, speed: float) -> None:
        self.location_belief = location_belief
        self.speed = speed

    def select_move(self) -> Move:
        """Return a move based on the agent's location.
        
        This is the planner."""

        return Move(self.speed, Heading(Cardinal.NORTH))
