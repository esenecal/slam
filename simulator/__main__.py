import math

from simulator.agent.agent import Agent
from simulator.environment.environment import Environment
from simulator.environment.schema.rectangle_obstacle import RectangleObstacle
from simulator.logger.logger import Logger
from simulator.runs.interfaces.run import Run
from simulator.runs.mapping_run import MappingRun
from simulator.schema.coords import Coords
from simulator.schema.sonar_config import SonarConfig


def main():

    # config
    obstacles = {
        RectangleObstacle(Coords(-2, 3), Coords(4, 4)),
        RectangleObstacle(Coords(-5, -2), Coords(-4, 1)),
        RectangleObstacle(Coords(-4, -4), Coords(-3, -3)),
        RectangleObstacle(Coords(-2, -3), Coords(0, -2)),
        RectangleObstacle(Coords(2, -4), Coords(3, -2)),
    }
    env = Environment(16, 16, Coords(0, 0), obstacles)
    agent = Agent(
        Coords(0, 0),
        0.1,
        30,
        30,
        env.width,
        env.height,
        SonarConfig(.1, math.radians(30), .2)
    )

    # Plotting

    # number of steps for the sim.
    num_steps = 100

    run: Run = MappingRun(
        env=env,
        agent=agent,
        num_steps=num_steps,
        logger=Logger("logs", "mapping"),
    )

    run.init()
    run.run()
    run.end()


if __name__ == "__main__":
    main()
