from simulator.environment.environment import Environment
from simulator.environment.schema.rectangle_obstacle import RectangleObstacle
from simulator.model.sensor import sensor
from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading


def test_sensor_east():

    env = Environment(
        env_width=10,
        env_height=10,
        agent_location=Coords(1, 1),
        obstacles={RectangleObstacle(Coords(2, -4), Coords(3, 4))},
    )

    reading = sensor(env, Heading(Cardinal.EAST))

    assert reading.R == 1.0


def test_sensor_north():

    env = Environment(
        env_width=10,
        env_height=10,
        agent_location=Coords(0, 2),
        obstacles={RectangleObstacle(Coords(-1, 4), Coords(3, 5))},
    )

    reading = sensor(env, Heading(Cardinal.NORTH))

    assert reading.R == 2.0


def test_sensor_south():

    env = Environment(
        env_width=10,
        env_height=10,
        agent_location=Coords(1, -1),
        obstacles={RectangleObstacle(Coords(-3, -5), Coords(4, -4))},
    )

    reading = sensor(env, Heading(Cardinal.SOUTH))

    assert reading.R == 3.0


def test_sensor_west():

    env = Environment(
        env_width=10,
        env_height=10,
        agent_location=Coords(3, 4),
        obstacles={RectangleObstacle(Coords(-3, -4), Coords(-2, 4))},
    )

    reading = sensor(env, Heading(Cardinal.WEST))

    assert reading.R == 5.0


def test_no_obstacles():

    env = Environment(
        env_width=10,
        env_height=10,
        agent_location=Coords(1, 5),
        obstacles=set(),
    )

    read_north = sensor(env, Heading(Cardinal.NORTH))
    read_east = sensor(env, Heading(Cardinal.EAST))
    read_south = sensor(env, Heading(Cardinal.SOUTH))
    read_west = sensor(env, Heading(Cardinal.WEST))

    assert read_north.R == 0
    assert read_east.R == 4
    assert read_south.R == 10
    assert read_west.R == 6
