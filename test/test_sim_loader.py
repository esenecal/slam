from plotting.sim_loader import SimLoader
from simulator.schema.coords import Coords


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