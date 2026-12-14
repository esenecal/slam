import numpy as np

from simulator.schema.coords import Coords
from simulator.schema.line_segment import LineSegment
from simulator.util import dist_between_points, get_least_norm, get_norm_of_line_seg, if_intersect


def test_if_intersect():
    """From previous project."""
    ab = LineSegment(np.array([1, 0]),
                    np.array([1, 1]))
    uv = LineSegment(np.array([0, 0]),
                    np.array([2, 1]))

    p = if_intersect(ab, uv)

    assert p == Coords(1, .5)

def test_get_least_norm():
    """From previous project."""
    u = LineSegment(np.array([1, 0]),
                    np.array([1, 1]))
    v = LineSegment(np.array([0, 0]),
                    np.array([2, 1]))

    p = get_least_norm([u, v])

    assert p == u

def test_get_norm_of_line_seg():
    dist = get_norm_of_line_seg(LineSegment(np.array([0,0]), np.array([0,1])))

    assert dist == 1

def test_dist_between_points():
    dist = dist_between_points(Coords(0, 1), Coords(5,-2))

    assert np.sqrt(34) == dist