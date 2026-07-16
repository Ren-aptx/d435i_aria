import os
import json

from .bag_reader import BagReader


TF_TOPIC="/tf_static"


class TfExporter:


    def __init__(self, bag_path):

        self.bag_path=bag_path

        self.reader=BagReader(
            bag_path
        )


    def export(self):

        output=os.path.join(
            self.bag_path,
            "camera_imu_extrinsics.json"
        )


        for msg in self.reader.messages(
            TF_TOPIC
        ):

            for tf in msg.transforms:

                if (
                    tf.header.frame_id
                    ==
                    "camera_link"
                    and
                    tf.child_frame_id
                    ==
                    "camera_color_frame"
                ):

                    data={

                    "imu_frame":
                    "camera_imu_frame",

                    "camera_frame":
                    "camera_color_optical_frame",


                    "translation":[

                    tf.transform.translation.x,

                    tf.transform.translation.y,

                    tf.transform.translation.z

                    ],


                    "rotation":[

                    tf.transform.rotation.x,

                    tf.transform.rotation.y,

                    tf.transform.rotation.z,

                    tf.transform.rotation.w

                    ]

                    }


                    with open(
                        output,
                        "w"
                    ) as f:

                        json.dump(
                            data,
                            f,
                            indent=4
                        )


                    print(
                        "Saved:",
                        output
                    )

                    return