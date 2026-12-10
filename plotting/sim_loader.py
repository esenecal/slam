import csv
import re

from simulator.environment.environment import Environment
from simulator.environment.schema.rectangle_obstacle import RectangleObstacle
from simulator.schema.coords import Coords


class SimLoader:

    def __init__(self, path: str, base_name: str) -> None:
        """Load simlation data from a csv and convert it to Python objects."""

        # https://docs.python.org/3/library/csv.html
        
        self.stub = path + "/" + base_name

        # dialect--the expected format of the env file.
        csv.register_dialect('')

    def read_env(self) -> Environment:

        # Read information about the environment.
        with open(self.stub + "_env.csv") as e:
            row_list = list(csv.reader(e))
            # https://stackoverflow.com/questions/3790848/how-can-i-create-a-list-of-elements-from-an-iterator-convert-the-iterator-to-a
            
            # 2nd row defines bounds.
            # https://stackoverflow.com/questions/379906/how-do-i-parse-a-string-to-a-float-or-int
            env_width = int(float(row_list[1][3])) * 2
            env_height = int(float(row_list[1][2])) * 2

            obstacles: set[RectangleObstacle] = set()
            # iterate and construct obstacles.
            for i in range(3, len(row_list)):
                row = row_list[i]
                lower_left = self.convert_str_to_coords(row[1])
                upper_right = self.convert_str_to_coords(row[3])
                obstacles.add(RectangleObstacle(lower_left, upper_right))

            # agent location does not matter here.
            return Environment(env_width, env_height, Coords(0,0), obstacles)

    def read_state(self) -> None:
        pass


    @staticmethod
    def convert_str_to_coords(string: str) -> Coords:
        # ensure that the string meets the pattern of (, -?, digits, comma, -?, digits, )
        # thanks to chat gpt-6 luna for catching the unescaped .
        if not re.match("^\\(-?\\d+\\.?\\d*,-?\\d+\\.?\\d*\\)$", string):
            # thanks duck duck go AI for telling me about re.error
            raise re.error("Encoded coordinate does not meet proper syntax.")

        # get numbers as a string.
        num_string = re.findall("-?\\d+\\.?\\d*,-?\\d+\\.?\\d*", string)[0]

        # We now have num,num. Split at ,
        x_y = num_string.split(",")

        # Extract x and y, convert to float.
        x = float(x_y[0])
        y = float(x_y[1])

        return Coords(x, y)
        