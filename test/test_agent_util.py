from simulator.agent.util import angle_of_line_and_axis
from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading


def test_calculate_theta_horizontal():
    s = Coords(3, 2)
    p = Coords(0, 0)

    direction = Heading(Cardinal.WEST)

    result = angle_of_line_and_axis(s, p, direction)
    assert round(result, 4) == .5880

def test_caluclate_theta_vertical():
    s = Coords(5, 4)
    p = Coords(0, 0)

    direction = Heading(Cardinal.NORTH)

    result = angle_of_line_and_axis(s, p, direction)
    assert round(result, 4) == .8961