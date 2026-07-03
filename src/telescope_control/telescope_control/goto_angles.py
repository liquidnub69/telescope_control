#!/usr/bin/env python3

import argparse

import rclpy

from rclpy.node import Node

from telescope_control.telescope_controller import TelescopeController


class GotoAngles(Node):

    def __init__(self, azimuth, altitude):

        super().__init__("goto_angles")

        self.controller = TelescopeController(self)

        self.controller.move_to(
            azimuth_deg=azimuth,
            altitude_deg=altitude,
            seconds=4,
        )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("--az", type=float, required=True)

    parser.add_argument("--alt", type=float, required=True)

    args = parser.parse_args()

    rclpy.init()

    node = GotoAngles(args.az, args.alt)

    rclpy.spin_once(node, timeout_sec=5)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()