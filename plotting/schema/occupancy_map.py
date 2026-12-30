from dataclasses import dataclass


@dataclass
class OccupancyMap:
    """2 dimensional lists containing floats from -1 to 1, where negative values indicate empty space
    and positive values indicate occupied space."""
    map: list[list[float]]