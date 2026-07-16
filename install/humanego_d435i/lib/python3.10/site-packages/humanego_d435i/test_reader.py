from humanego_d435i.bag_reader import BagReader

reader = BagReader(
    "/home/tenda/HumanEgoData/session_20260716_100157"
)

print(reader.topics())

count = 0

for msg in reader.messages(
    "/camera/camera/color/image_raw"
):

    count += 1

    if count < 5:

        print(
            msg.width,
            msg.height
        )

print(count)