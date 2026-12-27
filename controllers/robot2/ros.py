import sys, pathlib
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
from shared.hardware import robot

import rclpy
from controller import Robot
from shared.ros_link import RosLink

rclpy.init()
link = RosLink(robot, 'robot2', 'robot1')