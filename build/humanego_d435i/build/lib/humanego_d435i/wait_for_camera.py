#!/usr/bin/env python3

import rclpy

from rclpy.node import Node

from sensor_msgs.msg import Image


class WaitForCamera(Node):

    def __init__(self):

        super().__init__("wait_for_camera")

        self.ready = False

        self.sub = self.create_subscription(
            Image,
            "/camera/camera/color/image_raw",
            self.callback,
            10
        )

        self.get_logger().info("Waiting for first RGB frame...")


    def callback(self, msg):

        if self.ready:
            return

        self.ready = True

        self.get_logger().info(
            f"Camera Ready! ({msg.width}x{msg.height})"
        )

        rclpy.shutdown()



def main():

    rclpy.init()

    node = WaitForCamera()

    rclpy.spin(node)



if __name__ == "__main__":
    main()