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

    image = loader.load(
        args.image,
    )

    gray = utils.grayscale(
        image,
    )

    blurred = utils.blur(
        gray,
    )

    binary = utils.threshold(
        blurred,
    )

    stars = detector.detect(
        binary,
    )

    print()

    print(
        f"Detected Stars: {len(stars)}"
    )

    print()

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