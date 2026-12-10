from dataclasses import dataclass

from simulator.schema.coords import Coords


@dataclass
class StateData:
    agent_loc_steps: list[Coords]
    loc_bel_steps: list[Coords]