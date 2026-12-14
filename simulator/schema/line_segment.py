from dataclasses import dataclass

import numpy as np


@dataclass()
class LineSegment:
    # https://stackoverflow.com/questions/35673895/type-hinting-annotation-pep-484-for-numpy-ndarray
    start_point: np.typing.NDArray[np.float64]
    end_point: np.typing.NDArray[np.float64]
