from dataclasses import dataclass

from plotting.schema.occupancy_map import OccupancyMap


@dataclass
class OccupancyMapSteps:
    """Contains a list, containing 2 dimensional lists containing floats from -1 to 1, where negative values indicate empty space
    and positive values indicate occupied space.
    """
    steps: list[OccupancyMap]
