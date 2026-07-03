#!/usr/bin/env python3

import math

from rclpy.action import ActionClient

from control_msgs.action import FollowJointTrajectory

from trajectory_msgs.msg import JointTrajectoryPoint

from builtin_interfaces.msg import Duration


class TelescopeController:

    def __init__(self, node):

        self.node = node

        self.client = ActionClient(
            node,
            FollowJointTrajectory,
            "/telescope_controller/follow_joint_trajectory",
        )

        self.node.get_logger().info(
            "Waiting for telescope controller..."
        )

        self.client.wait_for_server()

        self.node.get_logger().info(
            "Controller connected."
        )


    def move_to(
        self,
        azimuth_deg,
        altitude_deg,
        seconds=3,
    ):

        goal = FollowJointTrajectory.Goal()

        goal.trajectory.joint_names = [
            "azimuth_joint",
            "altitude_joint",
        ]

        point = JointTrajectoryPoint()

        point.positions = [

            math.radians(azimuth_deg),

            math.radians(altitude_deg),

        ]

        point.time_from_start = Duration(
            sec=seconds,
        )

        goal.trajectory.points.append(point)

        self.client.send_goal_async(goal)