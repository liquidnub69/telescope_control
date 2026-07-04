#!/usr/bin/env python3

import argparse

from telescope_vision.image_loader import ImageLoader
from telescope_vision.image_utils import ImageUtils
from telescope_vision.blob_detector import BlobDetector
from telescope_vision.catalog import StarCatalog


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
    catalog = StarCatalog()

    image = loader.load(args.image)

    gray = utils.grayscale(image)
    blurred = utils.blur(gray)
    binary = utils.threshold(blurred)

    stars = detector.detect(
        gray,
        binary,
    )

    catalog_stars = catalog.load()

    print()

    print(
        f"Detected Stars : {len(stars)}"
    )

    print(
        f"Catalog Stars  : {len(catalog_stars)}"
    )

    print()

    print("Catalog")

    print("---------------------------")

    for star in catalog_stars:

        print(
            f"{star.name:12s}"
            f" Mag={star.magnitude:5.2f}"
            f" RA={star.ra:7.2f}"
            f" Dec={star.dec:7.2f}"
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