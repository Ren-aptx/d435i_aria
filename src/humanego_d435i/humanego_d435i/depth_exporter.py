import os
import csv

import cv2

from cv_bridge import CvBridge

from .bag_reader import BagReader



DEPTH_TOPIC = (
    "/camera/camera/aligned_depth_to_color/image_raw"
)



class DepthExporter:


    def __init__(self, bag_path):

        self.bag_path = bag_path


        self.reader = BagReader(
            bag_path
        )


        self.bridge = CvBridge()


        self.output_dir = os.path.join(
            bag_path,
            "depth"
        )


        os.makedirs(
            self.output_dir,
            exist_ok=True
        )



    def export(self):


        timestamp_file = os.path.join(
            self.bag_path,
            "depth_timestamps.csv"
        )


        count = 0


        with open(
            timestamp_file,
            "w",
            newline=""
        ) as f:


            writer = csv.writer(f)


            writer.writerow(
                [
                    "frame_id",
                    "timestamp_ns"
                ]
            )


            for msg in self.reader.messages(
                DEPTH_TOPIC
            ):


                depth = self.bridge.imgmsg_to_cv2(
                    msg,
                    desired_encoding="passthrough"
                )


                filename = os.path.join(
                    self.output_dir,
                    f"{count:06d}.png"
                )


                cv2.imwrite(
                    filename,
                    depth
                )


                timestamp = (
                    msg.header.stamp.sec
                    *
                    1000000000
                    +
                    msg.header.stamp.nanosec
                )


                writer.writerow(
                    [
                        count,
                        timestamp
                    ]
                )


                if count % 100 == 0:

                    print(
                        f"Saved {count}"
                    )


                count += 1



        print()

        print(
            "Depth Export Finished"
        )

        print(
            "Frames:",
            count
        )