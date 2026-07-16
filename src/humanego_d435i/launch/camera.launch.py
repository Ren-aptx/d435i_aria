from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    realsense_node = Node(
        package="realsense2_camera",
        executable="realsense2_camera_node",
        name="camera",
        output="screen",

        parameters=[{

            # RGB
            "enable_color": True,

            # Depth
            "enable_depth": True,

            # IMU
            "enable_gyro": True,
            "enable_accel": True,

            # Sync
            "enable_sync": True,

            # Align depth to RGB
            "align_depth.enable": True,

            # IMU fusion
            "unite_imu_method": 2,

            # Resolution
            "rgb_camera.color_profile": "848x480x30",
            "depth_module.depth_profile": "848x480x30",

        }]
    )


    return LaunchDescription([
        realsense_node
    ])