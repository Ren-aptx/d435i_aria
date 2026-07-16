from humanego_d435i.bag_reader import BagReader


bag = "/home/tenda/HumanEgoData/session_20260716_100157"


reader = BagReader(bag)


print("Topics:")
for t in reader.topics():

    print(t)



rgb="/camera/camera/color/image_raw"

imu="/camera/camera/imu"


print()

print(
    "RGB:",
    reader.count(rgb)
)


print(
    "IMU:",
    reader.count(imu)
)



print("First RGB frame:")


for msg in reader.messages(rgb):

    print(
        msg.width,
        msg.height
    )

    break