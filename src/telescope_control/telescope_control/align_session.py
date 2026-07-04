#!/usr/bin/env python3

import subprocess

import rclpy
from rclpy.node import Node


OBJECTS = [
    "Jupiter",
    "Saturn",
    "Mars",
    "Moon",
]


class AlignSession(Node):

    def __init__(self):

        super().__init__("align_session")

        self.get_logger().info("")

        self.get_logger().info("==============================")
        self.get_logger().info(" Telescope Alignment Wizard")
        self.get_logger().info("==============================")

        self.run_alignment()

    def choose_object(self, number):

        self.get_logger().info("")

        self.get_logger().info(
            f"Choose alignment object #{number}"
        )

        for i, obj in enumerate(OBJECTS, start=1):

            print(f"{i}. {obj}")

        while True:

            try:

                choice = int(input("\nSelection: "))

                if 1 <= choice <= len(OBJECTS):

                    return OBJECTS[choice - 1]

            except ValueError:
                pass

            print("Invalid selection.")

    def run_alignment(self):

        first = self.choose_object(1)

        self.get_logger().info(
            f"Starting alignment using {first}"
        )

        subprocess.run([
            "ros2",
            "run",
            "telescope_control",
            "align_star",
            "--object",
            first,
        ])

        second = self.choose_object(2)

        self.get_logger().info(
            f"Starting alignment using {second}"
        )

        subprocess.run([
            "ros2",
            "run",
            "telescope_control",
            "align_star",
            "--object",
            second,
        ])

        self.get_logger().info("")

        self.get_logger().info("==============================")
        self.get_logger().info(" Alignment Finished ")
        self.get_logger().info("==============================")


def main():

    rclpy.init()

    node = AlignSession()

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()