from shared.hardware import robot, TIME_STEP

cam = robot.getDevice("camera"); cam.enable(TIME_STEP)
W, H = cam.getWidth(), cam.getHeight()