from simulator.schema.coords import Coords


class Agent:

    location_belief: Coords
    speed: float

    def __init__(self,
                 location_belief: Coords,
                 speed: float) -> None:
        self.location_belief = location_belief
        self.speed = speed