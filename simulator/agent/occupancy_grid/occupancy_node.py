from dataclasses import dataclass
from typing import Any


@dataclass
class OccupancyNode:
    """Contains a float from -1 to 1.
    -1 to 0 defines an likely empty node.
    0 to 1 defines a likely occupied node.
    Value of 0 defines an unknown node.

    See Moravec and Elfes.

    - probability: float defining the map value for this node, -1 to 1.
    - emp: the probability, 0-1, of the cell being empty.
    - occ: the probability, 0-1, of the cell being occupied.
    """
    probability: float
    emp: float
    occ: float

    def __init__(self, probability: float, emp: float, occ: float):
        if probability < -1 or probability > 1:
            raise ValueError("OccupancyNode must have probability [-1, 1].")
        if emp < 0 or emp > 1:
            raise ValueError("emp must have probability [0, 1].")
        if occ < 0 or occ > 1:
            raise ValueError("occ must have probability [0, 1].")
        self.probability = probability
        self.emp = emp
        self.occ = occ

    def __repr__(self) -> str:
        return f"({self.probability},{self.emp},{self.occ})"