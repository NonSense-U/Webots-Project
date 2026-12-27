import math
from controller import Robot
from shared.config import MAX_WHEEL

robot = Robot()
TIME_STEP = int(robot.getBasicTimeStep())

wheels = [robot.getDevice(n) for n in ("wheel1", "wheel2", "wheel3", "wheel4")]

for w in wheels:
    w.setPosition(float("inf"))
    w.setVelocity(0.0)

gps = robot.getDevice("gps")
gps.enable(TIME_STEP)

imu = robot.getDevice("imu")
imu.enable(TIME_STEP)


def set_base(vx, vy, wz):
    speeds = [
        vx + vy + wz,
        vx - vy - wz,
        vx - vy + wz,
        vx + vy - wz
    ]

    biggest = max(abs(s) for s in speeds)

    if biggest > MAX_WHEEL:
        speeds = [s * MAX_WHEEL / biggest for s in speeds]

    for w, s in zip(wheels, speeds):
        w.setVelocity(s)


def stop():
    set_base(0, 0, 0)


def get_pose():
    x, y, _ = gps.getValues()
    yaw = imu.getRollPitchYaw()[2]
    return x, y, yaw