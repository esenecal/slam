import math

from simulator.agent.probability_functions import (
    probability_angle,
    probability_empty,
    probability_empty_range,
    probability_occupied,
    probability_occupied_range,
)
from simulator.agent.util import calculate_theta
from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading
from simulator.util import dist_between_points


def test_probability_empty_range():
    s = Coords(0, 0)
    p = Coords(1, 0.2)
    # direction = Heading(Cardinal.EAST)

    delta = dist_between_points(s, p)

    R = 2
    R_min = 0
    epsilon = 0.2

    result = probability_empty_range(delta, R, R_min, epsilon)
    print(result)
    assert round(result, 3) == 0.679


def test_probability_angle():
    s = Coords(0, 0)
    p = Coords(1, 0.2)
    direction = Heading(Cardinal.EAST)

    theta = calculate_theta(s, p, direction)

    omega = math.pi / 6

    result = probability_angle(theta, omega)
    print(result)
    assert round(result, 4) == 0.4315


def test_probability_empty():
    s = Coords(0, 0)
    p = Coords(1, 0.2)
    direction = Heading(Cardinal.EAST)
    delta = dist_between_points(s, p)
    theta = calculate_theta(s, p, direction)

    R = 2
    R_min = 0
    epsilon = 0.2
    omega = math.pi / 6

    result = probability_empty(delta, R, R_min, epsilon, theta, omega)
    assert round(result, 4) == 0.2930


def test_probability_occupied_range():
    s = Coords(0, 0)
    p = Coords(2.1, 0)
    delta = dist_between_points(s, p)

    R = 2
    epsilon = 0.2

    result = probability_occupied_range(delta, R, epsilon)
    assert round(result, 2) == 0.75


def test_probability_occupied():
    s = Coords(0, 0)
    p = Coords(2.1, 0)
    direction = Heading(Cardinal.EAST)
    delta = dist_between_points(s, p)
    theta = calculate_theta(s, p, direction)

    R = 2
    epsilon = 0.2
    omega = math.pi / 6

    result = probability_occupied(delta, R, epsilon, theta, omega)
    assert probability_angle(theta, omega) == 1
    assert round(result, 2) == 0.75
