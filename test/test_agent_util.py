from simulator.agent.util import calculate_theta
from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading


def test_calculate_theta_horizontal():
    s = Coords(3, 2)
    p = Coords(0, 0)

    direction = Heading(Cardinal.WEST)

    result = calculate_theta(s, p, direction)
    assert round(result, 4) == .5880

def test_caluclate_theta_vertical():
    s = Coords(5, 4)
    p = Coords(0, 0)

    direction = Heading(Cardinal.NORTH)

    result = calculate_theta(s, p, direction)
    assert round(result, 4) == .8961