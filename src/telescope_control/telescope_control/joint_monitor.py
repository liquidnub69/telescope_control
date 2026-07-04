#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from telescope_control.joint_reader import JointReader


class JointMonitor(Node):

    def __init__(self):

        super().__init__("joint_monitor")

        self.reader = JointReader(self)

        self.timer = self.create_timer(
            0.5,
            self.print_joints,
        )

        self.get_logger().info(
            "Monitoring telescope joints..."
        )

    def print_joints(self):

        if not self.reader.ready():
            return

        self.get_logger().info(
            f"Azimuth : {self.reader.azimuth:.2f}°"
        )

        self.get_logger().info(
            f"Altitude: {self.reader.altitude:.2f}°"
        )


def main():

    rclpy.init()

    node = JointMonitor()

    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()