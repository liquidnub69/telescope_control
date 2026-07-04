from dataclasses import dataclass

from telescope_vision.star import Star


@dataclass
class Triangle:

    star1: Star

    star2: Star

    star3: Star

    d12: float

    d23: float

    d31: float