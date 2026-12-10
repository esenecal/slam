from simulator.agent.agent import Agent
from simulator.environment.environment import Environment
from simulator.logger.logger import Logger
from simulator.model.move_agent import move_agent
from simulator.plotting.plot_sim import PlotSim
from simulator.runs.interfaces.run import Run


class MappingRun(Run):
    
    def __init__(self, env: Environment, agent: Agent, num_steps: int, logger: Logger, plotter: PlotSim):
        """Initialize a mapping run, in which an agent maps an unknown environment. The agent knows 
        its location.
        """
        self.env = env
        self.agent = agent
        self.num_steps = num_steps
        self.logger = logger
        self.plotter = plotter

    def init(self) -> None:
        self.plotter.plot_environment(self.env)
        self.logger.log_environment(self.env)

    def run(self) -> None:
        """Main simulation loop."""

        print("Begin sim")
        for i in range(self.num_steps):

            # select next movement for the agent
            next_move = self.agent.select_move()

            # execute this move
            move_agent(self.env, next_move, None)

            # log
            self.logger.log_step(i, self.env, self.agent)

            if i % 10 == 0:
                print("Step: " + str(i))

        print("End sim")

    def end(self) -> None:
        """Final tasks to be completed after the main simulation run."""
        self.logger.close()
        self.plotter.show_plot()
