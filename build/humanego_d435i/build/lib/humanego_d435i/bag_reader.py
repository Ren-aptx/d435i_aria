import rosbag2_py

from rclpy.serialization import deserialize_message
from rosidl_runtime_py.utilities import get_message


class BagReader:

    def __init__(self, bag_path):

        self.bag_path = bag_path

        storage_options = rosbag2_py.StorageOptions(
            uri=bag_path,
            storage_id="sqlite3"
        )

        converter_options = rosbag2_py.ConverterOptions(
            input_serialization_format="cdr",
            output_serialization_format="cdr"
        )

        self.reader = rosbag2_py.SequentialReader()

        self.reader.open(
            storage_options,
            converter_options
        )

        topic_types = self.reader.get_all_topics_and_types()

        self.type_map = {
            topic.name: topic.type
            for topic in topic_types
        }

    def topics(self):

        return list(self.type_map.keys())

    def messages(self, topic_name):

        while self.reader.has_next():

            topic, data, timestamp = self.reader.read_next()

            if topic != topic_name:
                continue

            msg_type = get_message(
                self.type_map[topic]
            )

            msg = deserialize_message(
                data,
                msg_type
            )

            yield msg