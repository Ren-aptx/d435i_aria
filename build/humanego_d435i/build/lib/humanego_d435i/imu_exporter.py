import os
import csv

from .bag_reader import BagReader


IMU_TOPIC = (
    "/camera/camera/imu"
)


class ImuExporter:


    def __init__(self, bag_path):

        self.bag_path = bag_path

        self.reader = BagReader(
            bag_path
        )



    def export(self):


        output_file = os.path.join(
            self.bag_path,
            "imu.csv"
        )


        count = 0


        with open(
            output_file,
            "w",
            newline=""
        ) as f:


            writer = csv.writer(f)


            writer.writerow(
                [
                    "timestamp_ns",

                    "gyro_x",
                    "gyro_y",
                    "gyro_z",

                    "accel_x",
                    "accel_y",
                    "accel_z",

                    "qx",
                    "qy",
                    "qz",
                    "qw"
                ]
            )



            for msg in self.reader.messages(
                IMU_TOPIC
            ):


                timestamp = (
                    msg.header.stamp.sec
                    *
                    1000000000
                    +
                    msg.header.stamp.nanosec
                )


                writer.writerow(
                    [

                    timestamp,


                    msg.angular_velocity.x,
                    msg.angular_velocity.y,
                    msg.angular_velocity.z,


                    msg.linear_acceleration.x,
                    msg.linear_acceleration.y,
                    msg.linear_acceleration.z,


                    msg.orientation.x,
                    msg.orientation.y,
                    msg.orientation.z,
                    msg.orientation.w

                    ]
                )


                if count % 1000 == 0:

                    print(
                        f"Saved {count}"
                    )


                count += 1



        print()

        print(
            "IMU Export Finished"
        )

        print(
            "Frames:",
            count
        )