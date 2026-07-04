from telescope_vision.triangle_normalizer import TriangleNormalizer


class TriangleMatcher:

    def __init__(self):

        self.normalizer = TriangleNormalizer()

    def describe(self, triangles):

        descriptions = []

        for triangle in triangles:

            descriptions.append(

                self.normalizer.normalize(
                    triangle
                )

            )

        return descriptions