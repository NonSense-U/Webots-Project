from controller import Robot

robot = Robot()
dt = int(robot.getBasicTimeStep())
name = robot.getName()          # "youbot1" or "youbot2"

camera = robot.getDevice("camera")
camera.enable(dt)
gps = robot.getDevice("gps");  gps.enable(dt)
imu = robot.getDevice("imu");  imu.enable(dt)

print(name, "controller started")

while robot.step(dt) != -1:
    pass