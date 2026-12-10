import pytest

from plotting.schema.state_data import StateData
from plotting.sim_loader import SimLoader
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