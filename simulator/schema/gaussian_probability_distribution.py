import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FormatStrFormatter, MultipleLocator


class GaussianNoiseDistribution:
    """Contains attributes of a gaussian curve noise is drawn from. Pulled from a separate particle filter project I did."""

    # Pulled from a previous project of mine.

    mean: float
    standard_dev: float

    def __init__(self, mean: float, standard_dev: float) -> None:
        """Creates a NoiseDistribution with a random gaussian distribution. w initialized as 0 is not provided."""
        self.mean = mean
        self.standard_dev = standard_dev

    def get_random_sample(self) -> float:
        """Get a random sample from the gaussian distribution."""
        # create a generator. https://numpy.org/doc/stable/reference/random/generated/numpy.random.normal.html
        rng = np.random.default_rng()
        return rng.normal(self.mean, self.standard_dev)

    def plot_distribution(self) -> None:
        """Create a visual distribution of this processNoise curve."""
        # https://matplotlib.org/stable/plot_types/stats/hist_plot.html
        # https://numpy.org/doc/stable/reference/random/generated/numpy.random.normal.html
        # https://www.geeksforgeeks.org/python/formatting-axes-in-python-matplotlib/
        plt.style.use("_mpl-gallery")
        rng = np.random.default_rng()
        x = rng.normal(self.mean, self.standard_dev, 500)

        # plot
        _fig, ax = plt.subplots()
        plt.subplots_adjust(left=0.1, bottom=0.1)

        ax.xaxis.set_major_locator(MultipleLocator(1))
        ax.xaxis.set_major_formatter(FormatStrFormatter("%d"))

        _count, bins, _ignored = plt.hist(x, 30, density=True)

        ax.plot(
            bins,
            1
            / (self.standard_dev * np.sqrt(2 * np.pi))
            * np.exp(-((bins - self.mean) ** 2) / (2 * self.standard_dev**2)),
            color="red",
            linewidth=2,
        )

        plt.show()
