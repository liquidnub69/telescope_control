#!/usr/bin/env python3

import rclpy

from rclpy.node import Node

from telescope_control.telescope_controller import TelescopeController

from telescope_control.astronomy import get_alt_az


from telescope_control.config import LATITUDE, LONGITUDE

class Tracker(Node):

    def __init__(self):

        super().__init__("tracker")

        self.controller = TelescopeController(self)

        self.object_name = "jupiter"

        self.timer = self.create_timer(
            1.0,
            self.update_tracking,
        )


    def update_tracking(self):

        az, alt = get_alt_az(
            self.object_name,
            LATITUDE,
            LONGITUDE,
        )

        self.get_logger().info(
            f"Az={az:.2f}  Alt={alt:.2f}"
        )

        self.controller.move_to(
            azimuth_deg=az,
            altitude_deg=alt,
            seconds=1,
        )


def main():

    rclpy.init()

    node = Tracker()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()