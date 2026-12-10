from dataclasses import dataclass

from simulator.schema.heading import Heading


@dataclass
class Move:
    distance: float
    direction: Heading