import csv

from simulator.environment.environment import Environment


class Logger:
    def __init__(self, root_path: str, output_filename: str) -> None:
        # https://www.geeksforgeeks.org/python/writing-csv-files-in-python/
        # https://docs.python.org/3/library/csv.html

        self.file_path = root_path + "/" + output_filename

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