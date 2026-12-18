from dataclasses import dataclass
from typing import Any


@dataclass
class OccupancyNode:
    """Contains a float from 0 to 1, the probability of something being in this node, and the bounds of the node."""
    probability: float

    def __init__(self, probability: float):
        if probability <= -1 or probability >= 1:
            raise ValueError("OccupancyNode must have probability (-1, 1).")
        self.probability = probability