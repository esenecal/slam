from simulator.environment.environment import Environment
from simulator.schema.coords import Coords
from simulator.schema.gaussian_probability_distribution import GaussianNoiseDistribution
from simulator.schema.heading import Cardinal
from simulator.schema.move import Move


def move_agent(
    env: Environment, move: Move, noise_distribution: GaussianNoiseDistribution | None
) -> None:
    """Move an agent with"""

    # If noise_distribution is not provided, we use no noise.
    if noise_distribution == None:
        noise = 0
    else:
        noise = noise_distribution.get_random_sample()

    # get previous agent location.
    prev = env.agent_location

    dist = move.distance + noise

    # Depending on direction, return the new coordinate.
    # round the result to 5 decimal places. This is to ensure some sort of accuracy but also
    # discourage floating point errors.
    match move.direction.value:
        case Cardinal.NORTH:
            new = Coords(prev.x, round(prev.y + dist, 5))
        case Cardinal.EAST:
            new = Coords(round(prev.x + dist, 5), prev.y)
        case Cardinal.SOUTH:
            new = Coords(prev.x, round(prev.y - dist, 5))
        case Cardinal.EAST:
            new = Coords(round(prev.x - dist, 5), prev.y)
        case _:
            raise ValueError("Cardinal direction not in move.")

    # Update
    env.agent_location = new
