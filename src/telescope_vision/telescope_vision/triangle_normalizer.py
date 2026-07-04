class TriangleNormalizer:

    def normalize(self, triangle):

        lengths = sorted(
            [
                triangle.d12,
                triangle.d23,
                triangle.d31,
            ],
            reverse=True,
        )

        longest = lengths[0]

        return (
            1.0,
            lengths[1] / longest,
            lengths[2] / longest,
        )