import csv

from simulator.agent.agent import Agent
from simulator.environment.environment import Environment


class Logger:
    def __init__(self, root_path: str, output_filename: str) -> None:
        # https://www.geeksforgeeks.org/python/writing-csv-files-in-python/
        # https://docs.python.org/3/library/csv.html

        self.file_path = root_path + "/" + output_filename

        self.state_csv = open(self.file_path + "_state.csv", 'w', newline='')
        self.state_writer = csv.writer(self.state_csv)

        self.occupancy_csv = open(self.file_path + "_occupancy.csv", 'w', newline='')
        self.occupancy_writer = csv.writer(self.occupancy_csv)

        # Initial description
        self.state_writer.writerow(["step", "agent_location", "location_belief"])
        self.occupancy_writer.writerow(["step", "occupancy_map"])

    def close(self):
        # example code this was based off of was provided by google search AI.
        if not self.state_csv.closed:
            self.state_csv.close()
        if not self.occupancy_csv.closed:
            self.occupancy_csv.close()

    def log_environment(self, env: Environment):
        """Called once at the beginning of the run to log environment data"""
        with open(self.file_path + "_env.csv", 'w', newline='') as envcsv:
            env_writer = csv.writer(envcsv)

            # write env bounds
            env_writer.writerow(["bottom_bound", "left_bound", "top_bound", "right_bound"])
            env_writer.writerow([env.bottom_bound, env.left_bound, env.top_bound, env.right_bound])

            # write obstacle data
            env_writer.writerow(["RectangleObstacle", "lower_left", "upper_left", "upper_right", "upper_left"])
            for o in env.obstacles:
                env_writer.writerow(["RO", o.lower_left, o.upper_left, o.upper_right, o.upper_left])

    def log_step(self, step: int, env: Environment, agent: Agent):
        # log the state at one step.
        self.state_writer.writerow([step, env.agent_location, agent.location_belief])

        # only record the -1-1 probability value.
        probability_map: list[list[float]] = [
                [
                    agent.map.grid[y][x].probability for x in range(len(agent.map.grid[y]))
                ] for y in range(len(agent.map.grid))
            ]
        self.occupancy_writer.writerow([step, probability_map])