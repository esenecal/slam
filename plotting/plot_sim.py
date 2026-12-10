from matplotlib import animation, pyplot as plt
from matplotlib.patches import Rectangle

from plotting.schema.environment_data import EnvironmentData
from plotting.schema.state_data import StateData
from plotting.sim_loader import SimLoader


class PlotSim:
    def __init__(self, interval: int, sim_loader: SimLoader):
        """Create a PlotSim for creating simulator animations.

        Attributes:
        - interval: the interval in ms of the animation."""
        self.interval = interval

        # Load the steps and whatnot
        self.env: EnvironmentData = sim_loader.read_env()
        self.state_data: StateData = sim_loader.read_state()

        # create matplotlib subplots.
        self.fig, self.ax = plt.subplots()
        self.state_scat = self.ax.scatter([],[])

    def plot_environment(self) -> None:
        """Plot the environment as the background of the animation."""

        # https://www.geeksforgeeks.org/python/how-to-draw-shapes-in-matplotlib-with-python/

        for r in self.env.obstacles:
            rect_w = r.lower_right.x - r.lower_left.x
            rect_h = r.upper_left.y - r.lower_left.y
            rect = Rectangle(
                # use the lower left corner as the point of origin.
                (r.lower_left.x, r.lower_left.y),
                width=rect_w,
                height=rect_h,
                color="black",
            )
            self.ax.add_patch(rect)

            # set limits to the environment dimensions.
        self.ax.set_xlim(self.env.left_bound, self.env.right_bound)
        self.ax.set_ylim(self.env.bottom_bound, self.env.top_bound)

        self.ax.set_box_aspect(1)

    def plot_state(self, frame) -> None:
        """Plot an animation of the state."""
        

    def save_animation(self, path: str, filename: str):
        ani = animation.FuncAnimation(
            fig=self.fig,
            func=self.plot_state,
            # agent_loc_steps and belief were already checked to be the same length.
            frames=len(self.state_data.agent_loc_steps),
            interval=self.interval,
            # Google search AI suggested turning this on to smooth out the animation.
            blit=False
        )
        # save file.
        ani.save(filename=path + "/" + filename + ".gif",
                 writer="pillow")

    def show_plot(self):
        plt.show()
