import os
import argparse
import rosbag2_py
import cv2
import csv

from cv_bridge import CvBridge
from rclpy.serialization import deserialize_message
from rosidl_runtime_py.utilities import get_message


TOPIC = "/camera/camera/color/image_raw"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("bag_path")
    args = parser.parse_args()

    bridge = CvBridge()

    output_dir = os.path.join(args.bag_path, "rgb")
    os.makedirs(output_dir, exist_ok=True)

    timestamp_file = os.path.join(
        args.bag_path,
        "rgb_timestamps.csv"
    )
    
    storage_options = rosbag2_py.StorageOptions(
        uri=args.bag_path,
        storage_id="sqlite3"
    )

    converter_options = rosbag2_py.ConverterOptions(
        input_serialization_format="cdr",
        output_serialization_format="cdr"
    )

    reader = rosbag2_py.SequentialReader()
    reader.open(storage_options, converter_options)

    topic_types = reader.get_all_topics_and_types()
    type_map = {t.name: t.type for t in topic_types}

    # 打开 CSV 文件并写入表头
    with open(timestamp_file, 'w', newline='') as csvfile:
        csv_writer = csv.writer(csvfile)
        csv_writer.writerow(["frame", "timestamp_ns"])

        count = 0

        while reader.has_next():
            topic, data, t = reader.read_next()

            if topic != TOPIC:
                continue

            msg_type = get_message(type_map[topic])
            msg = deserialize_message(data, msg_type)

            frame_id = count  # 从0开始
            # 转换图像
            image = bridge.imgmsg_to_cv2(
                msg,
                desired_encoding="bgr8"
            )

            # 保存图像
            filename = os.path.join(
                output_dir,
                f"{frame_id:06d}.png"
            )
            cv2.imwrite(filename, image)

            # 提取时间戳
            timestamp_ns = (
                msg.header.stamp.sec * 1000000000
                + msg.header.stamp.nanosec
            )
            csv_writer.writerow([frame_id, timestamp_ns])

            count += 1

            # 进度显示
            if frame_id % 100 == 0:
                print(f"Saved {frame_id}")

    print()  # 换行
    print("Done.")
    print("RGB =", count)
    print(output_dir)


if __name__ == "__main__":
    main()