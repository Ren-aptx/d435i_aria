import os
import shutil
import csv


def load_timestamp(path):

    data=[]

    with open(path) as f:

        reader=csv.reader(f)

        next(reader)

        for row in reader:

            data.append(
                int(row[1])
            )

    return data



def main():

    import argparse


    parser=argparse.ArgumentParser()

    parser.add_argument(
        "session"
    )

    args=parser.parse_args()


    session=args.session


    rgb_ts=load_timestamp(
        os.path.join(
            session,
            "rgb_timestamps.csv"
        )
    )


    depth_ts=load_timestamp(
        os.path.join(
            session,
            "depth_timestamps.csv"
        )
    )


    out=os.path.join(
        session,
        "aligned"
    )


    os.makedirs(
        out+"/rgb",
        exist_ok=True
    )

    os.makedirs(
        out+"/depth",
        exist_ok=True
    )


    count=min(
        len(depth_ts),
        len(rgb_ts)-1
    )


    output_csv=os.path.join(
        out,
        "timestamps.csv"
    )


    with open(
        output_csv,
        "w",
        newline=""
    ) as f:


        writer=csv.writer(f)


        writer.writerow(
            [
            "index",
            "rgb_timestamp",
            "depth_timestamp"
            ]
        )


        for i in range(count):


            # rgb_index=i+1

            # depth_index=i
            rgb_index=i
            depth_index=i


            rgb_file=os.path.join(
                session,
                "rgb",
                f"{rgb_index:06d}.png"
            )


            depth_file=os.path.join(
                session,
                "depth",
                f"{depth_index:06d}.png"
            )


            shutil.copy(
                rgb_file,
                os.path.join(
                    out,
                    "rgb",
                    f"{i:06d}.png"
                )
            )


            shutil.copy(
                depth_file,
                os.path.join(
                    out,
                    "depth",
                    f"{i:06d}.png"
                )
            )


            writer.writerow(
                [
                i,
                rgb_ts[rgb_index],
                depth_ts[depth_index]
                ]
            )


    print(
        "RGB-D sync finished"
    )

    print(
        "Pairs:",
        count
    )



if __name__=="__main__":
    main()