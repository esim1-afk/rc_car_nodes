import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist
import time

class xbox_node(Node):
    def __init__(self):
        super().__init__('xbox_node')
        self.subscription = self.create_subscription(Joy, 'joy1', self.joy_callback, 10)
        self.publisher = self.create_publisher(Twist, 'rc_cmd', 10)
        self.max_speed = 1.0  # Adjust as needed
        self.max_steering = 1.0  # Adjust as needed

    def joy_callback(self, msg):
        twist = Twist()

        left_trigger = 1 - msg.axes[2]
        right_trigger = 1 - msg.axes[5]
        steering = msg.axes[0]

        speed = (right_trigger - left_trigger)/2 * self.max_speed

        twist.linear.x = speed
        twist.angular.z = steering * self.max_steering

        self.publisher.publish(twist)

def main(args=None):
    rclpy.init(args = args)
    node = xbox_node()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()