import itertools

from telescope_vision.geometry import Geometry
from telescope_vision.triangle import Triangle


class TriangleGenerator:

    def __init__(self):

        self.geometry = Geometry()

    def generate(
        self,
        stars,
        maximum=10,
    ):

        stars = stars[:maximum]

        triangles = []

        for s1, s2, s3 in itertools.combinations(
            stars,
            3,
        ):

            d12 = self.geometry.distance(
                s1,
                s2,
            )

            d23 = self.geometry.distance(
                s2,
                s3,
            )

            d31 = self.geometry.distance(
                s3,
                s1,
            )

            triangles.append(

                Triangle(
                    s1,
                    s2,
                    s3,
                    d12,
                    d23,
                    d31,
                )

            )

        return triangles