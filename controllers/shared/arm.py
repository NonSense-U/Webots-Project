from shared.hardware import robot, TIME_STEP
import config

arm = [robot.getDevice(n) for n in ("arm1", "arm2", "arm3", "arm4", "arm5")]
fingers = [robot.getDevice("finger::left"), robot.getDevice("finger::right")]

for m in arm:
    m.setVelocity(0.8)
    m.getPositionSensor().enable(TIME_STEP)

for f in fingers:
    f.setVelocity(0.03)
    f.getPositionSensor().enable(TIME_STEP)

F_MIN = fingers[0].getMinPosition()
F_MAX = fingers[0].getMaxPosition()

POSES = {
    "reset": (0.0, 1.57, -2.635, 1.78, 0.0),
    "front_plate": (0.0, -1.014, -0.336, -1.78, -0.0),
    "front_floor": (0, -0.97, -1.51, -0.66, 0),
    "over_plate": (0.0, 0.301, 0.720, 1.424, 0.0)
}

LIFT_POSES = {
    0: (-0.155, 0.688, 0.664, 0.388, -0.0),
    1: (0.155, 0.688, 0.664, 0.388, -0.0),
    2: (-0.115, 0.604, 0.677, 0.953, 0.0),
    3: (0.115, 0.604, 0.677, 0.953, 0.0),
}

CLEAR_POESE = {
    0: (-0.647, 0.897, 0.384, 1.779, -0.0),
    1: (0.647, 0.897, 0.384, 1.779, -0.0),
    2: (-0.155, 1.043, 0.084, 1.78, -0.0),
    3: (0.155, 1.043, 0.084, 1.78, -0.0),
}

SLOT_POSES = {
    0: (-0.155, 0.916, 0.384, 1.78, -0.0),
    1: (0.155, 0.916, 0.384, 1.78, -0.0),
    2: (-0.155, 1.043, 0.084, 1.78, -0.0),
    3: (0.155, 1.043, 0.084, 1.78, -0.0),
}


def wait(seconds):
    for _ in range(int(seconds * 1000 / TIME_STEP)):
        robot.step(TIME_STEP)


def move_arm(pose, timeout=8.0, tol=0.02):
    for m, p in zip(arm, pose):
        m.setPosition(p)
    t = 0.0
    while robot.step(TIME_STEP) != -1:
        t += TIME_STEP / 1000
        err = max(abs(m.getPositionSensor().getValue() - p) for m, p in zip(arm, pose))
        if err < tol or t > timeout:
            return err < tol
    wait(4)


def open_gripper():
    for f in fingers:
        f.setPosition(F_MAX)
    wait(1.0)


def close_gripper():
    for f in fingers:
        f.setAvailableForce(10)
        f.setPosition(F_MIN)
    wait(1.5)


FINGER_CUBE = 0.013
SQUEEZE = 0.006


def close_centered(force=20.0):
    for f in fingers:
        f.setVelocity(0.01)
        f.setAvailableForce(force)
        f.setPosition(FINGER_CUBE)

    last = None
    for _ in range(int(3000 / TIME_STEP)):
        robot.step(TIME_STEP)
        p = [f.getPositionSensor().getValue() for f in fingers]
        if last and max(abs(a - b) for a, b in zip(p, last)) < 2e-5:
            break
        last = p

    off = (p[0] - p[1]) / 2
    if abs(off) > 0.001:
        print(f"cube is {off*1000:.1f} mm off-centre between the fingers")

    for f in fingers:
        f.setPosition(FINGER_CUBE - SQUEEZE)

    wait(4)


def holding():
    pos = [f.getPositionSensor().getValue() for f in fingers]
    return min(pos) > F_MIN + 0.004


def loaded_count():
    return cubes_loaded


def reset_counter():
    global cubes_loaded
    cubes_loaded = 0


def setup():
    move_arm((-0.155, 0.688, 0.679, 1.573, 0.0))