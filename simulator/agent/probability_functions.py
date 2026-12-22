"""Probability density functions for occupancy grid nodes, as defined in Moravec and Elfes"""


def probability_empty(
    delta: float, R: float, R_min: float, epsilon: float, theta: float, omega: float
) -> float:
    """Calculate the probability of a node being empty.
    USES RADIANS.

    delta: distance from p (node) to s (sensor)
    R: sensor distance reading.
    R_min: minimum viable distance for something to be detected.
    epsilon: mean sonar deviation error.
    theta: angle between main beam axis and line formed by node and sensor.
    omega: beam aperture
    """
    
    p_e = probability_empty_range(delta, R, R_min, epsilon) * probability_angle(theta, omega)
    # check probability value.

    # concern: what about floating point errors?
    if p_e > 1 or p_e < 0:
        raise ValueError("Probability of empty must be between 0, 1, inclusive.")
    return p_e


def probability_empty_range(
    delta: float, R: float, R_min: float, epsilon: float
) -> float:
    """Calculate the probability of a node being empty based on range.

    delta: distance from p (node) to s (sensor)
    R: sensor distance reading.
    R_min: minimum viable distance for something to be detected.
    epsilon: mean sonar deviation error.
    """
    # for points between R_min, R - epsilon, inclusive.
    if delta >= R_min and delta <= R - epsilon:
        return 1 - ((delta - R_min) / (R - epsilon - R_min)) ** 2
    else:
        # otherwise, points are not in this range, and the probability is unknown.
        return 0


def probability_angle(theta: float, omega: float) -> float:
    """Calculate the probability of a node being occupied/empty based on range.

    USES RADIANS.
    theta: angle between main beam axis and line formed by node and sensor.
    omega: beam aperture
    """

    # for points between -omega/2 and omega/2, or within the beam aperture.
    if theta >= -omega / 2 and theta <= omega / 2:
        return 1 - ((2 * theta) / omega) ** 2
    else:
        # otherwise, unknown.
        return 0


def probability_occupied(delta: float, R: float, epsilon: float, theta: float, omega: float) -> float:
    """Calculate the probability of a node being occupied.
    USES RADIANS.

    delta: distance from p (node) to s (sensor)
    R: sensor distance reading.
    R_min: minimum viable distance for something to be detected.
    epsilon: mean sonar deviation error.
    theta: angle between main beam axis and line formed by node and sensor.
    omega: beam aperture
    """

    p_o = probability_occupied_range(delta, R, epsilon) * probability_angle(theta, omega)
    # check probability value.
    if p_o > 1 or p_o < 0:
        raise ValueError("Probability of occupied must be between 0, 1, inclusive.")
    return p_o


def probability_occupied_range(delta: float, R: float, epsilon: float) -> float:
    """Calculate the probability of a node being occupied based on range.

    delta: distance from p (node) to s (sensor)
    R: sensor distance reading.
    epsilon: mean sonar deviation error.
    """
    # calculate probability based on range for points within the range of sensor error
    if delta >= R - epsilon and delta <= R + epsilon:
        return 1 - ((delta - R) / epsilon)**2
    else:
        return 0
