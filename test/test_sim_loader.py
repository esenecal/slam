import pytest

from plotting.schema.occupancy_map import OccupancyMap
from plotting.schema.occupancy_map_steps import OccupancyMapSteps
from plotting.sim_loader import SimLoader
from simulator.environment.schema.rectangle_obstacle import RectangleObstacle
from simulator.schema.coords import Coords
from test.sim_loader_output.test_1_output import test_1_output


def test_convert():

    string = "(1234.9485,-11.1236676)"
    conversion = SimLoader.convert_str_to_coords(string)

    assert conversion == Coords(1234.9485, -11.1236676)


def test_convert_whole_numbers():

    string = "(0,-11)"
    conversion = SimLoader.convert_str_to_coords(string)

    assert conversion == Coords(0, -11)


def test_convert_leading_zero():

    string = "(01234,-001.1)"
    conversion = SimLoader.convert_str_to_coords(string)

    assert conversion == Coords(1234, -1.1)


def test_read_state():

    loader = SimLoader("test/sim_loader_input", "test_1")

    state_data = loader.read_state()
    print(state_data)
    print(test_1_output)

    assert state_data == test_1_output


def test_read_state_wrong_len():

    loader = SimLoader("test/sim_loader_input", "test_2")

    # https://stackoverflow.com/questions/23337471/how-do-i-properly-assert-that-an-exception-gets-raised-in-pytest
    with pytest.raises(ValueError):
        loader.read_state()


def test_read_env():

    loader = SimLoader("test/sim_loader_input", "test_1")

    env_data = loader.read_env()
    print(env_data)

    assert env_data.bottom_bound == -8
    assert env_data.left_bound == -8
    assert env_data.top_bound == 8
    assert env_data.right_bound == 8
    assert env_data.obstacles == {
        RectangleObstacle(Coords(-2, 3), Coords(4, 4)),
        RectangleObstacle(Coords(-5, -2), Coords(-4, 1)),
        RectangleObstacle(Coords(2, -4), Coords(3, -2)),
        RectangleObstacle(Coords(-4, -4), Coords(-3, -3)),
        RectangleObstacle(Coords(-2, -3), Coords(0, -2)),
    }

def test_convert_str_to_map():

    occupancy = "[[0, 1, 0, 0.0, 0.001, 0.1234]], [1, 1, 1, 1, 1, 1]"

    occ_map = SimLoader.convert_str_to_map(occupancy)

    assert occ_map == OccupancyMap([
        [0, 1, 0, 0.0, 0.001, 0.1234],
        [1, 1, 1, 1, 1, 1]
    ])

def test_read_occupancy():

    loader = SimLoader("test/sim_loader_input", "test_1")

    occ_steps = loader.read_occupancy()

    assert OccupancyMapSteps([
        OccupancyMap([[0, 1, 0, 0.0, 0.001, 0.1234], [1, 1, 1, 1, 1, 1]]),
        OccupancyMap([[0, 1, 0, 0.0, 0.001, 0.1234], [2, 2, 1, 1, 1, 1]])
    ]) == occ_steps