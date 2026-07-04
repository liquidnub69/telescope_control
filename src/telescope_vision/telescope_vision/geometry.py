import math


class Geometry:

    def distance(
        self,
        star1,
        star2,
    ):

        dx = star1.x - star2.x
        dy = star1.y - star2.y

        return math.sqrt(
            dx * dx +
            dy * dy
        )

    def angle(
        self,
        star1,
        star2,
    ):

        return math.atan2(
            star2.y - star1.y,
            star2.x - star1.x,
        )