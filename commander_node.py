import rclpy
from rclpy.node import Node
from keyboard_msgs.msg import Key
from ackermann_msgs.msg import AckermannDriveStamped

class commander(Node):
    def __init__(self):
        super().__init__('cmd')

        """
        Define publisher and subscriber
        """

    def key_callback(self, key_msg):
        if key_msg.code == # insert key code #:
            drive_msg = AckermannDriveStamped()
            drive_msg.drive.speed = 1.0

            """
            Send AckermannDriveStamped Message to vehicle
            """


def main():
    """
    Create Node spin here
    """