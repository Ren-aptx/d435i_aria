import argparse

from .imu_exporter import ImuExporter



def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "bag_path"
    )

    args = parser.parse_args()


    exporter = ImuExporter(
        args.bag_path
    )


    exporter.export()



if __name__ == "__main__":

    main()