from dataclasses import dataclass


@dataclass
class MountState:

    latitude: float = 18.5204
    longitude: float = 73.8567

    altitude_deg: float = 0.0
    azimuth_deg: float = 0.0

    tracking_enabled: bool = False

    tracking_object: str = ""

    slewing: bool = False