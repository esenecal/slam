from dataclasses import dataclass


@dataclass
class OccupancyNode:
    """Contains a float from -1 to 1.
    -1 to 0 defines an likely empty node.
    0 to 1 defines a likely occupied node.
    Value of 0 defines an unknown node.

    See Moravec and Elfes.
    """
    probability: float

    def __init__(self, probability: float):
        if probability < -1 or probability > 1:
            raise ValueError("OccupancyNode must have probability [-1, 1].")
        self.probability = probability