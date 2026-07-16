import argparse

from .camera_exporter import CameraExporter



def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "bag_path"
    )

    args = parser.parse_args()


    exporter = CameraExporter(
        args.bag_path
    )


    exporter.export()



if __name__ == "__main__":

    main()