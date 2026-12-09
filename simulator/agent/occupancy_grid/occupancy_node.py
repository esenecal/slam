from dataclasses import dataclass


@dataclass
class OccupancyNode:
    """Contains a float from 0 to 1, the probability of something being in this node."""
    probability: float
