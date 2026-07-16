import argparse

from .depth_exporter import DepthExporter



def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "bag_path"
    )


    args = parser.parse_args()


    exporter = DepthExporter(
        args.bag_path
    )


    exporter.export()



if __name__ == "__main__":

    main()