from dataclasses import dataclass


@dataclass
class CatalogStar:

    name: str

    ra: float

    dec: float

    magnitude: float