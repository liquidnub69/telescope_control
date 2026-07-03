#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from std_srvs.srv import Trigger

from telescope_interfaces.srv import GotoAltAz
from telescope_interfaces.srv import Align
from telescope_control.geometry import altaz_to_vector
from telescope_control.mount_state import MountState
from telescope_control.alignment import AlignmentState
from telescope_control.telescope_controller import TelescopeController
from telescope_control.astronomy import get_alt_az
from telescope_control.config import LATITUDE, LONGITUDE
from telescope_control.alignment_storage import (
    save_alignment,
    load_alignment,
)


class TelescopeManager(Node):

    def __init__(self):

        # MUST BE FIRST
        super().__init__("telescope_manager")

        self.state = MountState()

        self.alignment = AlignmentState()
        load_alignment(self.alignment)

        if self.alignment.aligned:
            self.get_logger().info(
                f"Loaded alignment "
                f"(ΔAz={self.alignment.az_offset:.3f}° "
                f"ΔAlt={self.alignment.alt_offset:.3f}°)"
            )

        self.controller = TelescopeController(self)

        self.tracking = False
        self.target_object = ""

        # Services

        self.service = self.create_service(
            GotoAltAz,
            "/telescope/goto_altaz",
            self.goto_callback,
        )

        self.align_service = self.create_service(
            Align,
            "/telescope/align",
            self.align_callback,
        )

        self.stop_service = self.create_service(
            Trigger,
            "/telescope/stop_tracking",
            self.stop_tracking_callback,
        )

        self.home_service = self.create_service(
            Trigger,
            "/telescope/home",
            self.home_callback,
        )

        # Tracking timer

        self.timer = self.create_timer(
            1.0,
            self.update_tracking,
        )

        self.get_logger().info("========== Telescope Manager ==========")
        self.get_logger().info("Ready.")
        self.get_logger().info("Waiting for GoTo requests...")

    # -----------------------------------------------------

    def goto_callback(self, request, response):

        corrected_az = (
            request.azimuth
            + self.alignment.az_offset
        )

        corrected_alt = (
            request.altitude
            + self.alignment.alt_offset
        )

        self.get_logger().info(
            f"Corrected command -> "
            f"Az={corrected_az:.2f}° "
            f"Alt={corrected_alt:.2f}°"
        )

        self.controller.move_to(
            corrected_az,
            corrected_alt,
            seconds=4,
        )

        self.state.azimuth_deg = request.azimuth
        self.state.altitude_deg = request.altitude

        self.tracking = request.track
        self.target_object = request.object_name

        if self.tracking:
            self.get_logger().info(
                f"Tracking {self.target_object}"
            )

        response.success = True
        response.message = "Move command accepted."

        return response

    # -----------------------------------------------------

    def update_tracking(self):

        if not self.tracking:
            return

        az, alt = get_alt_az(
            self.target_object,
            LATITUDE,
            LONGITUDE,
        )

        corrected_az, corrected_alt = (
         self.alignment.model.correct(
        az,
        alt,
    )
)

        self.get_logger().info(
            f"Tracking: "
            f"Az={az:.3f} "
            f"Alt={alt:.3f}"
        )

        self.get_logger().info(
            f"Corrected command -> "
            f"Az={corrected_az:.3f} "
            f"Alt={corrected_alt:.3f}"
        )

        self.controller.move_to(
            corrected_az,
            corrected_alt,
            seconds=1,
        )

        self.state.azimuth_deg = az
        self.state.altitude_deg = alt

    # -----------------------------------------------------

    def stop_tracking_callback(self, request, response):

        self.tracking = False

        self.get_logger().info(
            "Tracking stopped."
        )

        response.success = True
        response.message = "Tracking stopped."

        return response

    # -----------------------------------------------------

    def home_callback(self, request, response):

        self.tracking = False

        self.controller.move_to(
            0.0,
            0.0,
            seconds=5,
        )

        self.state.azimuth_deg = 0.0
        self.state.altitude_deg = 0.0

        self.get_logger().info(
            "Returning Home."
        )

        response.success = True
        response.message = "Returned to Home."

        return response

    # -----------------------------------------------------

    def align_callback(self, request, response):

     expected = altaz_to_vector(
        request.expected_azimuth,
        request.expected_altitude,
    )

     observed = altaz_to_vector(
        request.observed_azimuth,
        request.observed_altitude,
    )

     self.alignment.model.add_alignment_pair(
        expected,
        observed,
    )

     if self.alignment.model.compute_rotation():

        self.alignment.aligned = True

        save_alignment(self.alignment)

        self.get_logger().info("Pointing model updated.")

        self.get_logger().info(
    f"\nRotation Matrix:\n{self.alignment.model.rotation}"
)

     else:

        self.get_logger().info(
            "Stored first alignment star."
        )

     response.success = True
     response.message = "Alignment accepted."

     return response


def main():

    rclpy.init()

    node = TelescopeManager()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()