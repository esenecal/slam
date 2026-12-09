from simulator.agent.agent import Agent
from simulator.environment.environment import Environment


def mapping(env: Environment, agent: Agent, num_steps: int):

    for i in range(num_steps):

        if i % 10 == 0:
            print("Step: " + str(i))