from simulator.agent.agent import Agent
from simulator.environment.environment import Environment
from simulator.logger.logger import Logger
from simulator.model.move_agent import move_agent
from simulator.model.sensor import sensor
from simulator.runs.interfaces.run import Run
from simulator.schema.heading import Cardinal, Heading


class MappingRun(Run):
    def __init__(self, env: Environment, agent: Agent, num_steps: int, logger: Logger):
        """Initialize a mapping run, in which an agent maps an unknown environment. The agent knows
        its location.
        """
        self.env = env
        self.agent = agent
        self.num_steps = num_steps
        self.logger = logger

    def init(self) -> None:
        self.logger.log_environment(self.env)

    def run(self) -> None:
        """Main simulation loop."""

        print("Begin sim")

        # initial step
        self.logger.log_step(0, self.env, self.agent)

        for i in range(1, self.num_steps):
            # select next movement for the agent
            next_move = self.agent.select_move()

            # execute this move
            move_agent(self.env, next_move, None)

            # update location belief to be according to the movement.
            self.agent.update_location_belief(next_move)

            # Get new readings. These just return the distance detected.
            north = sensor(self.env, Heading(Cardinal.NORTH))
            east = sensor(self.env, Heading(Cardinal.EAST))
            south = sensor(self.env, Heading(Cardinal.SOUTH))
            west = sensor(self.env, Heading(Cardinal.WEST))
            readings = [north, east, south, west]

            # Update occupancy grid.
            for r in readings:
                self.agent.update_occupancy(r)

            # log
            self.logger.log_step(i, self.env, self.agent)

            if i % 10 == 0:
                print("Step: " + str(i))

        print("End sim")

    def end(self) -> None:
        """Final tasks to be completed after the main simulation run."""
        self.logger.close()
