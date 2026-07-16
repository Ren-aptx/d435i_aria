import argparse

from .image_exporter import ImageExporter



def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "bag_path"
    )

    args = parser.parse_args()


    exporter = ImageExporter(
        args.bag_path
    )

    exporter.export()



if __name__ == "__main__":

    main()