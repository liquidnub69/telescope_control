#!/usr/bin/env python3

import argparse

import rclpy
from rclpy.node import Node

from telescope_interfaces.srv import (
    GotoAltAz,
    Align,
)

from telescope_control.astronomy import get_alt_az
from telescope_control.config import (
    LATITUDE,
    LONGITUDE,
)
from telescope_control.joint_reader import JointReader


class AlignStar(Node):

    def __init__(self, object_name):

        super().__init__("align_star")

        self.object_name = object_name

        self.reader = JointReader(self)

        self.goto_client = self.create_client(
            GotoAltAz,
            "/telescope/goto_altaz",
        )

        self.align_client = self.create_client(
            Align,
            "/telescope/align",
        )

        self.get_logger().info(
            "Waiting for telescope manager..."
        )

        self.goto_client.wait_for_service()
        self.align_client.wait_for_service()

        self.get_logger().info(
            f"Aligning using {self.object_name}"
        )

        expected_az, expected_alt = get_alt_az(
            self.object_name,
            LATITUDE,
            LONGITUDE,
        )

        self.get_logger().info(
            f"GoTo:\n"
            f"Azimuth : {expected_az:.2f}°\n"
            f"Altitude: {expected_alt:.2f}°"
        )

        goto = GotoAltAz.Request()

        goto.azimuth = expected_az
        goto.altitude = expected_alt
        goto.object_name = self.object_name
        goto.track = False

        future = self.goto_client.call_async(
            goto
        )

        rclpy.spin_until_future_complete(
            self,
            future,
        )

        response = future.result()

        if not response.success:

            self.get_logger().error(
                response.message
            )

            return

        self.get_logger().info(
            response.message
        )

        input(
            "\nCenter the object in the telescope.\n"
            "Press ENTER when finished..."
        )

        self.get_logger().info(
            "Reading telescope encoders..."
        )

        while not self.reader.ready():

            rclpy.spin_once(
                self,
                timeout_sec=0.1,
            )

        observed_az = self.reader.azimuth
        observed_alt = self.reader.altitude

        self.get_logger().info(
            f"Observed Position\n"
            f"Azimuth : {observed_az:.2f}°\n"
            f"Altitude: {observed_alt:.2f}°"
        )

        align = Align.Request()

        align.expected_azimuth = expected_az
        align.expected_altitude = expected_alt

        align.observed_azimuth = observed_az
        align.observed_altitude = observed_alt

        future = self.align_client.call_async(
            align
        )

        rclpy.spin_until_future_complete(
            self,
            future,
        )

        response = future.result()

        if response.success:

            self.get_logger().info(
                response.message
            )

        else:

            self.get_logger().error(
                response.message
            )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--object",
        required=True,
        help="Object used for alignment",
    )

    args = parser.parse_args()

    rclpy.init()

    node = AlignStar(args.object)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()