from dataclasses import dataclass

from simulator.schema.coords import Coords
from simulator.schema.heading import Heading


@dataclass
class HitBelief:
    """The believed location of a sensor reading."""
    hit: Coords
    direction: Heading