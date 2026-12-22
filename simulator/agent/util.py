import numpy as np

from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading


def angle_of_line_and_axis(s: Coords, p: Coords, direction: Heading) -> float:
    """Calculates and returns the angle between point and a main beam axis. RETURNS IN RADIANS

    s: sensor location
    p: node location
    """
    # Chat GPT-6 provided the equation for calculating theta given a direction vector and an axis vector.

    if direction.value == Cardinal.NORTH or direction.value == Cardinal.SOUTH:
        axis_vector = np.array([0, 1])
    else:
        axis_vector = np.array([1, 0])

    # direction vector is p - s
    direction_vector = np.array([p.x - s.x, p.y - s.y])

    theta = np.arccos(np.abs(np.dot(direction_vector, axis_vector)) / (np.linalg.norm(direction_vector) * np.linalg.norm(axis_vector)))
    return theta