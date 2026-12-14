import numpy as np

from simulator.schema.coords import Coords
from simulator.schema.line_segment import LineSegment


def get_least_norm(line_segments: list[LineSegment]) -> LineSegment:
    """Return the vector with the lowest norm. Imported from a previous project."""

    least_norm_vector = line_segments[0]
    least_norm = np.linalg.norm(
        line_segments[0].end_point - line_segments[0].start_point
    )
    # https://stackoverflow.com/questions/1401712/how-can-the-euclidean-distance-be-calculated-with-numpy
    for i in range(1, len(line_segments)):
        norm = np.linalg.norm(line_segments[i].end_point - line_segments[i].start_point)
        if norm < least_norm:
            least_norm_vector = line_segments[i]
            least_norm = norm

    return least_norm_vector


def get_norm_of_line_seg(line_seg: LineSegment) -> float:
    """Get the norm of a line segment. Imported from a previous project."""
    a = line_seg.start_point
    b = line_seg.end_point
    return np.linalg.norm(b - a)


def dist_between_points(a: Coords, b: Coords) -> float:
    """Get the distance between two points. Imported from a previous project."""
    # convert points to a numpy array.
    a_vector = np.array([a.x, a.y])
    b_vector = np.array([b.x, b.y])
    return np.linalg.norm(b_vector - a_vector)


def if_intersect(ab: LineSegment, uv: LineSegment) -> None | Coords:
    """Check if these two line segments, ray and line_seg, intersect.

    If they do not intersect, return None. If they do, return the point of intersection.
    Imported from a previous project.
    """

    A = np.array(
        [
            [ab.end_point[0] - ab.start_point[0], uv.start_point[0] - uv.end_point[0]],
            [ab.end_point[1] - ab.start_point[1], uv.start_point[1] - uv.end_point[1]],
        ]
    )

    b = np.array(
        [uv.start_point[0] - ab.start_point[0], uv.start_point[1] - ab.start_point[1]]
    )

    if np.linalg.det(A) == 0:
        # not invertible.
        return None
    ts = np.linalg.solve(A, b)
    # t is associated with the line_seg, s is associated with the ray.
    t = ts[0]
    s = ts[1]
    # both t and s must be between 0 and 1, inclusive, for this to be a good solution.
    if t < 0 or t > 1 or s < 0 or s > 1:
        return None
    # The line segments intersect. Calculate the point of intersection
    p: np.typing.NDArray[np.float64] = uv.start_point + s * (
        uv.end_point - uv.start_point
    )
    return Coords(p[0], p[1])
