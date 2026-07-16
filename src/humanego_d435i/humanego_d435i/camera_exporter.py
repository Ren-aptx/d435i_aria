import os
import json

from .bag_reader import BagReader



CAMERA_TOPIC = (
    "/camera/camera/color/camera_info"
)



class CameraExporter:


    def __init__(self, bag_path):

        self.bag_path = bag_path

        self.reader = BagReader(
            bag_path
        )



    def export(self):


        output_file = os.path.join(
            self.bag_path,
            "camera_intrinsics.json"
        )


        for msg in self.reader.messages(
            CAMERA_TOPIC
        ):


            data = {

                "width":
                    msg.width,

                "height":
                    msg.height,


                "fx":
                    msg.k[0],

                "fy":
                    msg.k[4],

                "cx":
                    msg.k[2],

                "cy":
                    msg.k[5],


                "distortion_model":
                    msg.distortion_model,


                "distortion":
                    list(msg.d)

            }


            with open(
                output_file,
                "w"
            ) as f:

                json.dump(
                    data,
                    f,
                    indent=4
                )


            print(
                "Camera info saved:"
            )

            print(
                output_file
            )


            break