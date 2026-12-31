import csv
import re

from plotting.schema.environment_data import EnvironmentData
from plotting.schema.occupancy_map import OccupancyMap
from plotting.schema.occupancy_map_data import OccupancyMapData
from plotting.schema.state_data import StateData
from simulator.environment.schema.rectangle_obstacle import RectangleObstacle
from simulator.schema.coords import Coords


class SimLoader:
    def __init__(self, path: str, base_name: str) -> None:
        """Load simlation data from a csv and convert it to Python objects."""

        # https://docs.python.org/3/library/csv.html

        self.stub = path + "/" + base_name

        # dialect--the expected format of the env file.
        csv.register_dialect("")

    def read_env(self) -> EnvironmentData:
        """Read the env.csv log file and return an Environment object.

        agent_location is left at 0,0 as this env object is only meant to hold configuration data, not state data.
        """

        # Read information about the environment.
        with open(self.stub + "_env.csv") as e:
            row_list = list(csv.reader(e))
            # https://stackoverflow.com/questions/3790848/how-can-i-create-a-list-of-elements-from-an-iterator-convert-the-iterator-to-a

            # 2nd row defines bounds.
            # https://stackoverflow.com/questions/379906/how-do-i-parse-a-string-to-a-float-or-int
            bottom_bound = int(float(row_list[1][0]))
            left_bound = int(float(row_list[1][1]))
            top_bound = int(float(row_list[1][2]))
            right_bound = int(float(row_list[1][3]))

            obstacles: set[RectangleObstacle] = set()
            # iterate and construct obstacles.
            for i in range(3, len(row_list)):
                row = row_list[i]
                lower_left = self.convert_str_to_coords(row[1])
                upper_right = self.convert_str_to_coords(row[3])
                obstacles.add(RectangleObstacle(lower_left, upper_right))

            # agent location does not matter here.
            return EnvironmentData(
                bottom_bound=bottom_bound,
                left_bound=left_bound,
                top_bound=top_bound,
                right_bound=right_bound,
                obstacles=obstacles,
            )

    def read_state(self) -> StateData:
        """Read the state.csv log file and return two lists, one of the agent_location and other of the location_belief.

        Returns
        - state_data: StateData object
        """
        agent_loc_steps: list[Coords] = []
        loc_belief_steps: list[Coords] = []

        with open(self.stub + "_state.csv") as s:
            row_list = list(csv.reader(s))

            for i in range(1, len(row_list)):
                row = row_list[i]
                try:
                    # Get, convert, and add agent_location.
                    agent_loc_steps.append(self.convert_str_to_coords(row[1]))
                    # Get, convert, and add location_belief.
                    loc_belief_steps.append(self.convert_str_to_coords(row[2]))
                except IndexError:
                    raise ValueError(
                        "Number of steps for agent_location and location_belief are not the same."
                    )

        # # Ensure the two lists are the same length.
        # if len(agent_loc_steps) != len(loc_belief_steps):
        #     raise ValueError("Number of steps for agent_location and location_belief are not the same.")

        return StateData(agent_loc_steps, loc_belief_steps)

    def read_occupancy(self) -> OccupancyMapData:
        """Read the *_occupancy.csv file and return a list of 2 dimensional maps, containing -1 to 1 values.
        """

        occupancy_map_steps: list[OccupancyMap] = []

        with open(self.stub + "_occupancy.csv") as o:
            # list of all rows in occupancy.csv
            row_list = list(csv.reader(o))

            for i in range(1, len(row_list)):
                # for each row, construct the steps.
                row = row_list[i]
                occupancy_map_steps.append(self.convert_str_to_map(row[1]))
                print(f"Row {i} done.")

        return OccupancyMapData(occupancy_map_steps)      

    @staticmethod
    def convert_str_to_map(string: str) -> OccupancyMap:
        # split into each row

        occ_map: list[list[float]] = []

        # ChatGPT-6 Luna helped identify the necessity for ?: to except capture groups.
        rows = re.findall(r"\[(?:(?:-?0\.[0-9]+|0|1|-1)(?:, )?)+\]", string)

        # split along commas to get the values.
        for row in rows:
            # take off the first and last bracket.
            if row[0] != "[" or row[-1] != "]":
                raise ValueError("First or last char in string is not a bracket.")
            no_brackets = row[1:-1]
            # https://www.w3schools.com/python/ref_string_split.asp
            # https://stackoverflow.com/questions/1614236/how-do-i-convert-all-of-the-items-in-a-list-to-floats
            # split along commas to get the values.
            nums = [float(i) for i in no_brackets.split(",")]
            occ_map.append(nums)
            
        return OccupancyMap(occ_map)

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
