from launch import LaunchDescription
from launch.actions import (
    ExecuteProcess,
    SetEnvironmentVariable,
    RegisterEventHandler,
)

from launch.event_handlers import OnProcessExit

from launch_ros.actions import Node
from launch.substitutions import Command
from launch_ros.parameter_descriptions import ParameterValue

from ament_index_python.packages import get_package_share_directory

import os


def generate_launch_description():

    pkg_path = get_package_share_directory(
        "telescope_mount_description"
    )

    xacro_file = os.path.join(
        pkg_path,
        "xacro",
        "telescope_mount.urdf.xacro",
    )

    robot_description = ParameterValue(
        Command(["xacro ", xacro_file]),
        value_type=str,
    )

    rsp = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[{
            "robot_description": robot_description,
            "use_sim_time": True,
        }],
        output="screen",
    )

    ros_plugin_path = SetEnvironmentVariable(
        name="IGN_GAZEBO_SYSTEM_PLUGIN_PATH",
        value="/usr/lib/x86_64-linux-gnu/ign-gazebo-6/plugins:/opt/ros/humble/lib",
    )

    resource_path = SetEnvironmentVariable(
        name="IGN_GAZEBO_RESOURCE_PATH",
        value=os.path.dirname(pkg_path),
    )

    world_file = os.path.join(
        pkg_path,
        "worlds",
        "my_empty.sdf",
    )

    gazebo = ExecuteProcess(
        cmd=[
            "ign",
            "gazebo",
            "-r",
            world_file,
        ],
        output="screen",
    )

    spawn = Node(
        package="ros_gz_sim",
        executable="create",
        arguments=[
            "-world",
            "empty",
            "-topic",
            "robot_description",
            "-name",
            "telescope_mount",
        ],
        output="screen",
    )

    joint_state_broadcaster = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "joint_state_broadcaster",
        ],
        output="screen",
    )

    telescope_controller = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "telescope_controller",
        ],
        output="screen",
    )

    spawn_controllers = RegisterEventHandler(
        OnProcessExit(
            target_action=spawn,
            on_exit=[
                joint_state_broadcaster,
                telescope_controller,
            ],
        )
    )

    return LaunchDescription([
        ros_plugin_path,
        resource_path,
        rsp,
        gazebo,
        spawn,
        spawn_controllers,
    ])