from dataclasses import dataclass


@dataclass
class SensorReading:
    """R: the distance at which the sensor got a hit."""
    R: float