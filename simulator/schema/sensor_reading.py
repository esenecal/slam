from dataclasses import dataclass

from simulator.schema.heading import Heading


@dataclass
class SensorReading:
    """R: the distance at which the sensor got a hit.
    direction: the direction the sensor reading is in."""
    R: float
    direction: Heading