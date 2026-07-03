#!/usr/bin/env python3

import argparse

import rclpy

from rclpy.node import Node

from telescope_control.astronomy import get_alt_az
from telescope_control.config import LATITUDE, LONGITUDE

from telescope_interfaces.srv import GotoAltAz


class GotoObject(Node):

    def __init__(self):

        super().__init__("goto_object")

        self.client = self.create_client(
            GotoAltAz,
            "/telescope/goto_altaz",
        )

        self.client.wait_for_service()

    def goto(self, object_name):

        az, alt = get_alt_az(
            object_name,
            LATITUDE,
            LONGITUDE,
        )

        self.get_logger().info(
            f"{object_name}: Az={az:.2f} Alt={alt:.2f}"
        )

        req = GotoAltAz.Request()

        req.azimuth = az
        req.altitude = alt

        req.object_name = object_name
        req.track = True

        future = self.client.call_async(req)

        rclpy.spin_until_future_complete(self, future)

        self.get_logger().info(
            future.result().message
        )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--object",
        required=True,
    )

    args = parser.parse_args()

    rclpy.init()

    node = GotoObject()

    node.goto(args.object)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()