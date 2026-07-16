from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    return LaunchDescription([

        Node(
            package='realsense2_camera',
            executable='realsense2_camera_node',
            name='camera',

            parameters=[{

                # RGB
                "enable_color": True,

                # Depth
                "enable_depth": True,

                # IMU
                "enable_accel": True,
                "enable_gyro": True,

                # 对HumanEgo建议打开
                "enable_sync": True,
                "align_depth.enable": True,

                # 分辨率
                "rgb_camera.color_profile": "848x480x30",
                "depth_module.depth_profile": "848x480x30",

            }]
        )

    ])