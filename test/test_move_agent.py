from simulator.environment.environment import Environment
from simulator.model.move_agent import move_agent
from simulator.schema.coords import Coords
from simulator.schema.heading import Cardinal, Heading
from simulator.schema.move import Move


def test_move_agent_no_noise_success():

    env = Environment(
        env_width=10, env_height=10, agent_location=Coords(0, 0), obstacles=set()
    )

    move = Move(1, Heading(Cardinal.NORTH))

    move_agent(env, move, None)

    assert env.agent_location == Coords(0, 1)
