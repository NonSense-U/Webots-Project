import math
from .hardware import robot, TIME_STEP, get_pose, set_base, stop
from .config import K_POS, K_YAW, POS_TOL, YAW_TOL

def wrap(a):
    return math.atan2(math.sin(a), math.cos(a))

def go_to(tx, ty, tyaw=None):
    if tyaw is None:
        tyaw = get_pose()[2]
    while robot.step(TIME_STEP) != -1:
        x, y, yaw = get_pose()
        dx, dy = tx - x, ty - y
        ex = math.cos(yaw) * dx + math.sin(yaw) * dy
        ey = -math.sin(yaw) * dx + math.cos(yaw) * dy
        eyaw = wrap(tyaw - yaw)

        if math.hypot(dx, dy) < POS_TOL and abs(eyaw) < YAW_TOL:
            stop()
            return
        set_base(K_POS * ex, K_POS * ey, K_YAW * eyaw)

def settle(n=5):
    stop()
    for _ in range(n):
        robot.step(TIME_STEP)