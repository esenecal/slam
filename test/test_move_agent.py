from simulator.environment.environment import Environment
from simulator.model.move_agent import move_agent
from simulator.schema.coords import Coords
from simulator.schema.gaussian_probability_distribution import GaussianNoiseDistribution
from simulator.schema.heading import Cardinal, Heading
from simulator.schema.move import Move


def test_move_agent_no_noise_success():

    env = Environment(
        env_width=10, env_height=10, agent_location=Coords(0, 0), obstacles=set()
    )

    move = Move(1, Heading(Cardinal.NORTH))

    move_agent(env, move, None)

    assert env.agent_location == Coords(0, 1)

def test_move_agent_noise_success():

    tol = 4

    start = Coords(0, 0)

    env = Environment(
            env_width=10, env_height=10, agent_location=start, obstacles=set()
        )
    
    move = Move(10, Heading(Cardinal.NORTH))

    noise_dist = GaussianNoiseDistribution(0, 1)

    move_agent(env, move, noise_dist)

    assert abs(env.agent_location.y - 10) < tol

def test_move_agent_negative_no_noise():

    env = Environment(
        env_width=10, env_height=10, agent_location=Coords(0, 0), obstacles=set()
    )

    move = Move(-1, Heading(Cardinal.NORTH))

    move_agent(env, move, None)

    assert env.agent_location == Coords(0, -1)