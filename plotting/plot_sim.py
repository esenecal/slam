import numpy as np
from matplotlib import animation
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle

from plotting.schema.environment_data import EnvironmentData
from plotting.schema.occupancy_map_data import OccupancyMapData
from plotting.schema.state_data import StateData
from plotting.sim_loader import SimLoader


class PlotSim:
    def __init__(self, interval: int, sim_loader: SimLoader):
        """Create a PlotSim for creating simulator animations.

        Attributes:
        - interval: the interval in ms of the animation.
        - sim_loader: the simulation loader object that reads the csv logs.
        """
        self.interval = interval

        # Load the steps and whatnot
        print("Begin env load")
        self.env: EnvironmentData = sim_loader.read_env()
        print("Begin state load")
        self.state_data: StateData = sim_loader.read_state()
        print("Begin occ load")
        self.occ_data: OccupancyMapData = sim_loader.read_occupancy()
        print("Done loading")

        # create matplotlib subplots, horizontally placed.
        self.fig, (self.ax1, self.ax2) = plt.subplots(1, 2)

        self.agent_loc_scat = self.ax1.scatter([], [], c="blue", zorder=10)
        self.loc_bel_scat = self.ax1.scatter([], [], c="green", s=20, zorder=20)
        # https://stackoverflow.com/questions/10713004/find-length-of-2d-array-python
        self.occupancy_map = self.ax2.imshow(np.array(self.occ_data.steps[0].map))
        # luna-6 helped explain that I need to use set_clim.
        # https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.clim.html
        self.occupancy_map.set_clim(-1, 1)

        print(len(self.state_data.agent_loc_steps))
        print(len(self.occ_data.steps))

        self.ax1.grid(True)
        self.ax2.grid(True)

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
            self.ax1.add_patch(rect)

        # set limits to the environment dimensions.
        self.ax1.set_xlim(self.env.left_bound, self.env.right_bound)
        self.ax1.set_ylim(self.env.bottom_bound, self.env.top_bound)

        self.ax1.set_box_aspect(1)

        # set limits and whatnot for the second axis and imshow.
        self.ax2.set_xlim(self.env.left_bound, self.env.right_bound)
        self.ax2.set_ylim(self.env.bottom_bound, self.env.top_bound)
        # Chat GPT luna 6 helped me realize I needed to alter the extent.
        # https://stackoverflow.com/questions/32772618/how-do-i-update-the-extent-of-imshow-in-matplotlib
        self.occupancy_map.set_extent((self.env.left_bound, self.env.right_bound, self.env.bottom_bound, self.env.top_bound))

        self.ax2.set_box_aspect(1)

    def plot_state(self, frame) -> None:
        """Plot an animation of the state."""
        agent_loc = self.state_data.agent_loc_steps[frame]
        self.agent_loc_scat.set_offsets(np.array([agent_loc.x, agent_loc.y]))

        loc_bel = self.state_data.loc_bel_steps[frame]
        self.loc_bel_scat.set_offsets(np.array([loc_bel.x, loc_bel.y]))

        # DuckDuckGo AI helped provide the set_data.
        occ = np.array(self.occ_data.steps[frame].map)
        self.occupancy_map.set_data(occ)

    def save_animation(self, path: str, filename: str):
        ani = animation.FuncAnimation(
            fig=self.fig,
            func=self.plot_state,
            # agent_loc_steps and belief were already checked to be the same length.
            frames=len(self.state_data.agent_loc_steps),
            interval=self.interval,
            # Google search AI suggested turning this on to smooth out the animation.
            blit=False,
        )
        # save file.
        ani.save(filename=path + "/" + filename + ".gif", writer="pillow")

    # def save_occupancy_animation(self, path: str, filename: str):
    #     ani = animation.FuncAnimation(
    #         fig=
    #     )

    def show_plot(self):
        plt.show()
