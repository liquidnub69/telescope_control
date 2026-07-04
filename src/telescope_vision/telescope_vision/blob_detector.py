import cv2


class BlobDetector:

    def detect(
        self,
        binary_image,
    ):

        contours, _ = cv2.findContours(
            binary_image,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE,
        )

        stars = []

        for contour in contours:

            area = cv2.contourArea(
                contour,
            )

            if area < 2:

                continue

            moments = cv2.moments(
                contour,
            )

            if moments["m00"] == 0:

                continue

            cx = int(
                moments["m10"] /
                moments["m00"]
            )

            cy = int(
                moments["m01"] /
                moments["m00"]
            )

            stars.append(
                (cx, cy)
            )

        return stars

    def draw(
        self,
        image,
        stars,
    ):

        output = image.copy()

        for x, y in stars:

            cv2.circle(
                output,
                (x, y),
                8,
                (0, 255, 0),
                2,
            )

        return output