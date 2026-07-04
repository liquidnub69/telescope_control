#!/usr/bin/env python3

import cv2

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image

from cv_bridge import CvBridge


class CameraSubscriber(Node):

    def __init__(self):

        super().__init__("camera_subscriber")

        self.bridge = CvBridge()

        self.subscription = self.create_subscription(
            Image,
            "/camera/image_raw",
            self.image_callback,
            10,
        )

        self.get_logger().info(
            "Waiting for camera images..."
        )

    def image_callback(self, msg):

        image = self.bridge.imgmsg_to_cv2(
            msg,
            desired_encoding="bgr8",
        )

        cv2.imshow(
            "Camera",
            image,
        )

        cv2.waitKey(1)


def main():

    rclpy.init()

    node = CameraSubscriber()

    try:

        rclpy.spin(node)

    finally:

        cv2.destroyAllWindows()

        node.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()