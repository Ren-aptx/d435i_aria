#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image
from sensor_msgs.msg import CameraInfo
from sensor_msgs.msg import Imu

import os
import cv2
from cv_bridge import CvBridge


class HumanEgoRecorder(Node):

    def __init__(self):

        super().__init__("humanego_recorder")

        self.bridge = CvBridge()

        self.frame_id = 0

        os.makedirs("dataset/color", exist_ok=True)
        os.makedirs("dataset/depth", exist_ok=True)

        self.rgb_sub = self.create_subscription(
            Image,
            "/camera/camera/color/image_raw",
            self.rgb_callback,
            10
        )

        self.depth_sub = self.create_subscription(
            Image,
            "/camera/camera/aligned_depth_to_color/image_raw",
            self.depth_callback,
            10
        )

        self.imu_sub = self.create_subscription(
            Imu,
            "/camera/camera/imu",
            self.imu_callback,
            200
        )

        self.imu_file = open("dataset/imu.csv", "w")
        self.imu_file.write(
            "timestamp,ax,ay,az,gx,gy,gz\n"
        )

    def rgb_callback(self, msg):

        image = self.bridge.imgmsg_to_cv2(
            msg,
            desired_encoding="bgr8"
        )

        cv2.imwrite(
            f"dataset/color/{self.frame_id:06d}.png",
            image
        )

        self.frame_id += 1

    def depth_callback(self, msg):

        depth = self.bridge.imgmsg_to_cv2(
            msg,
            desired_encoding="passthrough"
        )

        cv2.imwrite(
            f"dataset/depth/{self.frame_id:06d}.png",
            depth
        )

    def imu_callback(self, msg):

        t = msg.header.stamp.sec + \
            msg.header.stamp.nanosec * 1e-9

        self.imu_file.write(
            f"{t},"
            f"{msg.linear_acceleration.x},"
            f"{msg.linear_acceleration.y},"
            f"{msg.linear_acceleration.z},"
            f"{msg.angular_velocity.x},"
            f"{msg.angular_velocity.y},"
            f"{msg.angular_velocity.z}\n"
        )


def main():

    rclpy.init()

    node = HumanEgoRecorder()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()