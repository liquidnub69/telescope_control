import csv
import os

from ament_index_python.packages import (
    get_package_share_directory,
)

from telescope_vision.catalog_star import CatalogStar


class StarCatalog:

    def __init__(self):

        share = get_package_share_directory(
            "telescope_vision"
        )

        self.filename = os.path.join(
            share,
            "data",
            "star_catalog.csv",
        )

    def load(self):

        stars = []

        with open(
            self.filename,
            newline="",
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                stars.append(

                    CatalogStar(

                        name=row["name"],

                        ra=float(
                            row["ra"]
                        ),

                        dec=float(
                            row["dec"]
                        ),

                        magnitude=float(
                            row["magnitude"]
                        ),

                    )

                )

        stars.sort(
            key=lambda s: s.magnitude
        )

        return stars