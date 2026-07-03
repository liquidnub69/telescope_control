import math
import numpy as np


def altaz_to_vector(az_deg, alt_deg):

    az = math.radians(az_deg)
    alt = math.radians(alt_deg)

    x = math.cos(alt) * math.cos(az)
    y = math.cos(alt) * math.sin(az)
    z = math.sin(alt)

    return np.array([x, y, z])


def vector_to_altaz(v):

    v = v / np.linalg.norm(v)

    x, y, z = v

    alt = math.degrees(math.asin(z))

    az = math.degrees(math.atan2(y, x))

    if az < 0:
        az += 360

    return az, alt


def apply_rotation(rotation, az, alt):

    v = altaz_to_vector(az, alt)

    v = rotation @ v

    return vector_to_altaz(v)