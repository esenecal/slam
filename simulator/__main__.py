from simulator.agent.agent import Agent
from simulator.environment.environment import Environment
from simulator.environment.schema.rectangle_obstacle import RectangleObstacle
from simulator.logger.logger import Logger
from simulator.loops.mapping import mapping
from simulator.plotting.plot_sim import PlotSim
from simulator.schema.coords import Coords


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
    agent = Agent(Coords(0,0), 0.1)

    # Plotting
    plotter = PlotSim(200)

    # number of steps for the sim.
    num_steps = 100

    print("Begin sim")
    mapping(env=env, 
            agent=agent, 
            num_steps=num_steps,
            logger=Logger("logs", "mapping"),
            plotter=plotter)
    print("End sim")

if __name__ == "__main__":
    main()