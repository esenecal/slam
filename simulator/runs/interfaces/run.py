from abc import ABC, abstractmethod

from simulator.agent.agent import Agent
from simulator.environment.environment import Environment
from simulator.logger.logger import Logger
from simulator.plotting.plot_sim import PlotSim


class Run(ABC):
    """Provides basic structure for a simulation run.
    
    A run is a specific configuration for the simulation. For instance, a mapping run only
    performs mapping. A localization run performs only localization. Etc.
    """

    # thanks to google AI for explaining ABC fields.
    env: Environment
    agent: Agent
    num_steps: int
    logger: Logger
    plotter: PlotSim

    @abstractmethod
    def __init__(self, env: Environment, agent: Agent, num_steps: int, logger: Logger, plotter: PlotSim) -> None:
        pass

    @abstractmethod
    def init(self) -> None:
        """Initial tasks to be performed prior to the simulation run."""

    @abstractmethod
    def run(self) -> None:
        """Main simulation loop."""

    @abstractmethod
    def end(self) -> None:
        """Final tasks to be completed after the main simulation run."""