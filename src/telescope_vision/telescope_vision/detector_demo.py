#!/usr/bin/env python3

import argparse

from telescope_vision.image_loader import ImageLoader
from telescope_vision.image_utils import ImageUtils
from telescope_vision.blob_detector import BlobDetector


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "image",
        help="Image filename",
    )

    args = parser.parse_args()

    loader = ImageLoader()
    utils = ImageUtils()
    detector = BlobDetector()

    image = loader.load(args.image)

    gray = utils.grayscale(image)
    blurred = utils.blur(gray)
    binary = utils.threshold(blurred)

    stars = detector.detect(
        gray,
        binary,
    )

    print()
    print(f"Detected Stars: {len(stars)}")
    print()

    print("Brightest Stars")
    print("----------------------------")

    for i, star in enumerate(stars[:10], start=1):

        print(
            f"{i:2d} "
            f"x={star.x:7.2f} "
            f"y={star.y:7.2f} "
            f"brightness={star.brightness:7.2f} "
            f"radius={star.radius:5.2f}"
        )

    output = detector.draw(
        image,
        stars,
    )

    utils.show(
        "Detected Stars",
        output,
    )


if __name__ == "__main__":
    main()