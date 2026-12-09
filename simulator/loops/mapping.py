from simulator.agent.agent import Agent
from simulator.environment.environment import Environment
from simulator.logger.logger import Logger
from simulator.plotting.plot_sim import PlotSim


def mapping(env: Environment, agent: Agent, num_steps: int, logger: Logger, plotter: PlotSim):

    plotter.plot_environment(env)
    for i in range(num_steps):

        if i % 10 == 0:
            print("Step: " + str(i))
    plotter.show_plot()
    