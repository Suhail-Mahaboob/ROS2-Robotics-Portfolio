#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist  # The standard message type for robot movement

class DrawCircleNode(Node):
    def __init__(self):
        super().__init__("draw_circle")
        # Create a publisher that sends speed commands to the '/turtle1/cmd_vel' topic
        self.cmd_vel_pub_ = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        # Create a timer that runs our callback function every 0.5 seconds
        self.timer_ = self.create_timer(0.5, self.send_velocity_command)
        self.get_logger().info("Draw Circle Node has been started!")

    def send_velocity_command(self):
        msg = Twist()
        msg.linear.x = 2.0   # Move forward at 2.0 m/s
        msg.angular.z = 1.0  # Turn at 1.0 rad/s (creates a circle!)
        self.cmd_vel_pub_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = DrawCircleNode()
    rclpy.spin(node)  # Keeps the node running continuously
    rclpy.shutdown()

if __name__ == '__main__':
    main()
