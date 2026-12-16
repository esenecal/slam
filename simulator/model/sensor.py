import numpy as np

from simulator.environment.environment import Environment
from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading
from simulator.schema.line_segment import LineSegment
from simulator.schema.sensor_reading import SensorReading
from simulator.util import dist_between_points, get_least_norm, if_intersect


def sensor(env: Environment, direction: Heading) -> SensorReading:
    """Returns a sensor reading.
    As sensor readings are based on the true location of the agent and
    the location of obstacles, we need global information.

    Based on a previous implementation I did in another project.
    """

    # see the Intersection of Two Lines notes. That provides the basis of the calculations.
    # The basic premise is that we draw a line (ray) from the agent to the world border. A limit can be created later.
    # We then iterate through all obstacles and check if there is an intersection between any of their segments and the ray.
    # If there are multiple, we take the intersection point closes to the agent (that is, with the smallest norm).
    # That point is a sensor reading. For now, we just add it to a map.

    # this first iteration focuses on a ray going north.

    # construct ray.
    # https://numpy.org/doc/stable/user/basics.types.html

    agent_loc = env.agent_location

    # iused to track the 
    scan_bound: Coords
    scan: LineSegment

    # Depending on the direction, draw a line segment from the agent's location to the corresponding
    # world boundary
    if direction.value == Cardinal.NORTH:
        scan = LineSegment(
            np.array([agent_loc.x, agent_loc.y]), np.array([agent_loc.x, env.top_bound])
        )
        scan_bound = Coords(agent_loc.x, env.top_bound)
    elif direction.value == Cardinal.EAST:
        scan = LineSegment(
            np.array([agent_loc.x, agent_loc.y]),
            np.array([env.right_bound, agent_loc.y]),
        )
        scan_bound = Coords(env.right_bound, agent_loc.y)
    elif direction.value == Cardinal.SOUTH:
        scan = LineSegment(
            np.array([agent_loc.x, agent_loc.y]),
            np.array([agent_loc.x, env.bottom_bound]),
        )
        scan_bound = Coords(agent_loc.x, env.bottom_bound)
    elif direction.value == Cardinal.WEST:
        # west
        scan = LineSegment(
            np.array([agent_loc.x, agent_loc.y]),
            np.array([env.left_bound, agent_loc.y]),
        )
        scan_bound = Coords(env.left_bound, agent_loc.y)
    else:
        raise ValueError("Cardinal direction required.")

    # contains all hits among all obstacles.
    hit_scans: list[LineSegment] = []

    for o in env.obstacles:
        # construct line segments for the obstacle.
        bottom = LineSegment(
            np.array([o.lower_left.x, o.lower_left.y]),
            np.array([o.lower_right.x, o.lower_right.y]),
        )
        top = LineSegment(
            np.array([o.upper_left.x, o.upper_left.y]),
            np.array([o.upper_right.x, o.upper_right.y]),
        )
        left = LineSegment(
            np.array([o.lower_left.x, o.lower_left.y]),
            np.array([o.upper_left.x, o.upper_left.y]),
        )
        right = LineSegment(
            np.array([o.lower_right.x, o.lower_right.y]),
            np.array([o.upper_right.x, o.upper_right.y]),
        )
        segments = [bottom, top, left, right]

        hits: list[LineSegment] = []
        for s in segments:
            # check if 
            point = if_intersect(s, scan)
            if point is not None:
                hits.append(
                    LineSegment(
                        # start of the scan vector is the agent's location.
                        np.array([agent_loc.x, agent_loc.y]),
                        # end is the point of intersection.
                        np.array([point.x, point.y]),
                    )
                )
        # we now have only valid hits. Add them to the hit scan list.
        hit_scans.extend(hits)

    # now check the hit scans.
    if len(hit_scans) == 0:
        # we, phenomenally, hit nothing. Thus, our hit is the boundary.
        sensor_hit = scan_bound
    elif len(hit_scans) == 1:
        # one hit. return it.
        sensor_hit = Coords(hit_scans[0].end_point[0], hit_scans[0].end_point[1])
    else:
        least_norm = get_least_norm(hit_scans)
        sensor_hit = Coords(least_norm.end_point[0], least_norm.end_point[1])

    # get and return the distance between the hit and the agent.
    # this can probably be cleaned up, as this is basically doing what get_least_norm does.
    dist = dist_between_points(agent_loc, Coords(sensor_hit.x,sensor_hit.y))
    # convert to float if needed.
    if isinstance(dist, np.float64):
        dist = dist.item()

    return SensorReading(dist, direction)
