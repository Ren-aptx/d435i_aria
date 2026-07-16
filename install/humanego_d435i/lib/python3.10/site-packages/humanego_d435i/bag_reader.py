import rosbag2_py

from rclpy.serialization import deserialize_message
from rosidl_runtime_py.utilities import get_message


class BagReader:


    def __init__(self, bag_path, verbose=False):

        self.bag_path = bag_path
        self.verbose = verbose
        self.topic_types = self._load_topics()


    def _create_reader(self):

        storage_options = rosbag2_py.StorageOptions(
            uri=self.bag_path,
            storage_id="sqlite3"
        )

        converter_options = rosbag2_py.ConverterOptions(
            input_serialization_format="cdr",
            output_serialization_format="cdr"
        )


        reader = rosbag2_py.SequentialReader()

        reader.open(
            storage_options,
            converter_options
        )

        return reader



    def _load_topics(self):

        reader = self._create_reader()

        topics = reader.get_all_topics_and_types()

        return {
            t.name:t.type
            for t in topics
        }



    def topics(self):

        return list(
            self.topic_types.keys()
        )



    def has_topic(self, topic):

        return topic in self.topic_types



    def message_type(self, topic):

        if not self.has_topic(topic):

            raise ValueError(
                f"Topic not found: {topic}"
            )

        return self.topic_types[topic]



    def messages(self, topic):


        if not self.has_topic(topic):

            raise ValueError(
                f"Topic not found: {topic}"
            )


        reader = self._create_reader()


        msg_type = get_message(
            self.topic_types[topic]
        )


        while reader.has_next():

            current_topic, data, timestamp = (
                reader.read_next()
            )


            if current_topic != topic:
                continue


            msg = deserialize_message(
                data,
                msg_type
            )


            yield msg



    def count(self, topic):

        total = 0

        for _ in self.messages(topic):

            total += 1

        return total