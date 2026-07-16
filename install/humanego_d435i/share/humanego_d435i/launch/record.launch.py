from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction
from launch_ros.actions import Node

import os
from datetime import datetime


def generate_launch_description():

    # 数据目录
    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )
    bag_path = os.path.expanduser(
        "~/HumanEgoData/session_" + timestamp
    )

    # D435i
    camera_node = Node(

        package="realsense2_camera",
        executable="realsense2_camera_node",
        name="camera",
        output="screen",
        parameters=[{
            "enable_color": True,
            "enable_depth": True,
            "enable_gyro": True,
            "enable_accel": True,
            "enable_infra": False,
            "enable_infra1": False,
            "enable_infra2": False,
            "unite_imu_method": 2,
            "enable_sync": True,
            "align_depth.enable": True,
            "rgb_camera.color_profile":
                "848x480x30",
            "depth_module.depth_profile":
                "848x480x30",
        }]
    )

    # rosbag
    bag_record = ExecuteProcess(
        cmd=[
            "ros2",
            "bag",
            "record",
            "-o",
            bag_path,

            # RGB
            "/camera/camera/color/image_raw",
            "/camera/camera/color/camera_info",

            # Depth
            "/camera/camera/aligned_depth_to_color/image_raw",
            "/camera/camera/depth/camera_info",

            # IMU
            "/camera/camera/imu",
            
            # TF
            "/tf_static"
        ],
        output="screen"

    )

    # 等待相机启动3秒
    delayed_record = TimerAction(
        period=3.0,
        actions=[bag_record]
    )

    return LaunchDescription([
        camera_node,
        delayed_record
    ])