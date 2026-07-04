#!/usr/bin/env python3

import argparse

import rclpy
from rclpy.node import Node


class AlignStar(Node):

    def __init__(self, object_name):

        super().__init__("align_star")

        self.object_name = object_name

        self.get_logger().info(
            f"Aligning using {self.object_name}"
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

    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()