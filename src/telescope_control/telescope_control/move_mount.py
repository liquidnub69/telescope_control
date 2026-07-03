#!/usr/bin/env python3

import rclpy

from rclpy.node import Node

from telescope_control.telescope_controller import TelescopeController


class MoveMount(Node):

    def __init__(self):

        super().__init__("move_mount")

        self.controller = TelescopeController(self)

        self.controller.move_to(
            azimuth_deg=90,
            altitude_deg=35,
            seconds=4,
        )


def main():

    rclpy.init()

    node = MoveMount()

    rclpy.spin_once(node, timeout_sec=5)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()