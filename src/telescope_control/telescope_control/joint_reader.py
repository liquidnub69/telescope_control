import math

from sensor_msgs.msg import JointState


class JointReader:

    def __init__(self, node):

        self.node = node

        self.azimuth = None
        self.altitude = None

        self.subscription = node.create_subscription(
            JointState,
            "/joint_states",
            self.callback,
            10,
        )

    def callback(self, msg):

        try:

            az_index = msg.name.index(
                "azimuth_joint"
            )

            alt_index = msg.name.index(
                "altitude_joint"
            )

        except ValueError:

            return

        self.azimuth = math.degrees(
            msg.position[az_index]
        )

        self.altitude = math.degrees(
            msg.position[alt_index]
        )

    def ready(self):

        return (
            self.azimuth is not None
            and
            self.altitude is not None
        )