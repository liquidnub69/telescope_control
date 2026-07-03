from skyfield.api import load, wgs84

ts = load.timescale()

planets = load("de421.bsp")

earth = planets["earth"]

OBJECTS = {
    "sun": planets["sun"],
    "moon": planets["moon"],
    "mars": planets["mars"],
    "jupiter": planets["jupiter barycenter"],
    "saturn": planets["saturn barycenter"],
}


def get_alt_az(
    object_name,
    latitude,
    longitude,
):

    t = ts.now()

    observer = earth + wgs84.latlon(
        latitude,
        longitude,
    )

    astro = observer.at(t).observe(
        OBJECTS[object_name.lower()]
    )

    apparent = astro.apparent()

    alt, az, distance = apparent.altaz()

    return (
        az.degrees,
        alt.degrees,
    )


if __name__ == "__main__":

    az, alt = get_alt_az(
        "jupiter",
        18.5204,
        73.8567,
    )

    print()

    print(f"Azimuth : {az:.2f}°")

    print(f"Altitude: {alt:.2f}°")

    print()