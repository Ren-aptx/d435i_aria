import argparse

from .tf_exporter import TfExporter


def main():

    parser=argparse.ArgumentParser()

    parser.add_argument(
        "bag_path"
    )

    args=parser.parse_args()


    TfExporter(
        args.bag_path
    ).export()


if __name__=="__main__":
    main()