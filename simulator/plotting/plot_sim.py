from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle

from simulator.environment.environment import Environment


class PlotSim:
    def __init__(self, interval: int):
        """Create a PlotSim for creating simulator animations.
        
        Attributes:
        - interval: the interval in ms of the animation."""
        self.interval = interval

        # create matplotlib subplots.
        self.fig, self.ax = plt.subplots()

    def plot_environment(self, env: Environment) -> None:

        # https://www.geeksforgeeks.org/python/how-to-draw-shapes-in-matplotlib-with-python/

        for r in env.obstacles:
            rect_w = r.lower_right.x - r.lower_left.x
            rect_h = r.upper_left.y - r.lower_left.y
            rect = Rectangle(
                # use the lower left corner as the point of origin.
                (r.lower_left.x, r.lower_left.y),
                width=rect_w,
                height=rect_h,
                color="black"
            )
            self.ax.add_patch(rect)

            # set limits to the environment dimensions.
        self.ax.set_xlim(env.left_bound, env.right_bound)
        self.ax.set_ylim(env.bottom_bound, env.top_bound)

        self.ax.set_box_aspect(1)

    def plot_step(self):
        """Called each step."""
        pass

    def show_plot(self):

        plt.show()