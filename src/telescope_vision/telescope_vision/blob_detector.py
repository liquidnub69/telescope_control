import math
import cv2

from telescope_vision.star import Star


class BlobDetector:

    def detect(
        self,
        gray_image,
        binary_image,
    ):

        contours, _ = cv2.findContours(
            binary_image,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE,
        )

        stars = []

        for contour in contours:

            area = cv2.contourArea(contour)

            if area < 2:
                continue

            moments = cv2.moments(contour)

            if moments["m00"] == 0:
                continue

            x = moments["m10"] / moments["m00"]
            y = moments["m01"] / moments["m00"]

            mask = cv2.drawContours(
                cv2.UMat(binary_image.shape[0], binary_image.shape[1], cv2.CV_8UC1).get(),
                [contour],
                -1,
                255,
                -1,
            )

            brightness = cv2.mean(
                gray_image,
                mask=mask,
            )[0]

            radius = math.sqrt(area / math.pi)

            stars.append(
                Star(
                    x=x,
                    y=y,
                    brightness=brightness,
                    radius=radius,
                )
            )

        stars.sort(
            key=lambda s: s.brightness,
            reverse=True,
        )

        return stars

    def draw(
        self,
        image,
        stars,
    ):

        output = image.copy()

        for star in stars:

            center = (
                int(star.x),
                int(star.y),
            )

            cv2.circle(
                output,
                center,
                int(max(star.radius, 4)),
                (0, 255, 0),
                2,
            )

            cv2.putText(
                output,
                f"{star.brightness:.0f}",
                (center[0] + 5, center[1] - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.4,
                (0, 255, 0),
                1,
            )

        return output