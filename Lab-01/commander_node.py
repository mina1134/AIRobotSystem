import rclpy
from rclpy.node import Node
from keyboard_msgs.msg import Key
from ackermann_msgs.msg import AckermannDriveStamped

class commander(Node):
    def __init__(self):
        super().__init__('cmd')

        self.drive_pub = self.create_publisher(AckermannDriveStamped, '/drive', 1)
        """
        Create a subsriber for receiving keyboard messages
        """

    def key_callback(self, key_msg):
        if key_msg.code == # key code #:
            drive_msg = AckermannDriveStamped()
            drive_msg.drive.speed = 1.0
            """
            Send AckermannDriveStamped Message to vehicle
            """

def main():
    """
    

    Create Node spin here
    
    
    """
