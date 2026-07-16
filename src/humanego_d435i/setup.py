from setuptools import setup
import os
from glob import glob

package_name = 'humanego_d435i'
setup(
    name=package_name,
    version='0.0.0',
    packages=[
        package_name
    ],
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            [
                'resource/' + package_name
            ]
        ),
        (
            'share/' + package_name,
            [
                'package.xml'
            ]
        ),
        (
            os.path.join(
                'share',
                package_name,
                'launch'
            ),
            glob('launch/*.launch.py')
        ),
    ],
    install_requires=[
        'setuptools'
    ],
    zip_safe=True,
    description='HumanEgo D435i recorder',
    license='Apache License 2.0',
    tests_require=[
        'pytest'
    ],
    entry_points={
        'console_scripts': [
            "wait_for_camera = humanego_d435i.wait_for_camera:main",
            'export_images = humanego_d435i.export_images:main',
            'export_depth = humanego_d435i.export_depth:main',
            'export_camera = humanego_d435i.export_camera:main',
            'export_imu = humanego_d435i.export_imu:main',
            'export_tf = humanego_d435i.export_tf:main',
        ],
    },
)