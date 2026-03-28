# Front Right: 0x11
# Middle Left: 0x12

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import can
import struct
import math
from sensor_msgs.msg import Joy

class can_node(Node):
    def __init__(self):
        super().__init__('can_node')
        self.subscription = self.create_subscription(Twist, "rc_cmd", self.cmd_callback, 10)
        self.bus = can.interface.Bus(interface='socketcan', channel='can0', bitrate=1000000)

        self.v = 0.0
        self.omega = 0.0
        self.timer = self.create_timer(0.1, self.send_commands)

    def cmd_callback(self, msg):
        self.v = msg.linear.x
        self.omega = msg.angular.z

    def create_msg(self, can_id, value):
        priority = 0x0
        command_id = 0x02 
        receiver_node_id = can_id
        sender_node_id = 1
        arbitration_id = (priority << 24 | command_id << 16 | receiver_node_id << 8 | sender_node_id)

        data = struct.pack(">f", float(value))

        message =  can.Message(arbitration_id=arbitration_id, data=data, is_extended_id=True)
        return message
    
    def send_commands(self):
        drive_cmd = self.create_msg(0x11, self.v)
        self.bus.send(drive_cmd)

        steer_cmd = self.create_msg(0x12, self.omega)
        self.bus.send(steer_cmd)

def main(args = None):
    rclpy.init(args = args)
    node = can_node()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()