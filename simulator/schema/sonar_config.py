from dataclasses import dataclass


@dataclass
class SonarConfig:
    """Defines sensor data. Used, alongside the range reading SensorReading, for occupancy.
    See Moravec and Elfes p.117
    - sonar_deviation: mean sonar deviation. Epsilon.
    - beam_aperture: aperture of the beam in RADIANS. 
    - range_min: the minimum distance that the sonar sensor can return a reading.
    """
    sonar_deviation: float
    beam_aperture: float
    range_min: float
    