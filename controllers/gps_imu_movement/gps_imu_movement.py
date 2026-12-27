import math
from controller import Robot


robot = Robot()
TIME_STEP = int(robot.getBasicTimeStep())
MAX_WHEEL = 10.0        # rad/s, keep below the motor limit (about 14.8)
K_POS = 6.0             # speed per metre of error
K_YAW = 3.0             # speed per radian of error
POS_TOL = 0.02          # metres
YAW_TOL = 0.03          # radians
DISTANCE_BETWEEN_TILES = 0.19
COLOR_MATRIX = []
CHECKPOINTS = {
    "starting_point" : [1.3, 0],
    "left_south_path" : [1.3, -1.6],
    "matrix" : {
        "start" : [0.53, -2,-2 * math.pi],
        "end" : [1.85, -2]
    }
}


wheels = [robot.getDevice(n) for n in ("wheel1", "wheel2", "wheel3", "wheel4")]
for w in wheels:
    w.setPosition(float("inf"))
    w.setVelocity(0.0)

gps = robot.getDevice("gps")
gps.enable(TIME_STEP)
imu = robot.getDevice("imu")
imu.enable(TIME_STEP)


def wrap(a):
    """Wrap an angle to [-pi, pi]."""
    return math.atan2(math.sin(a), math.cos(a))


def set_base(vx, vy, wz):
    """vx forward, vy left, wz counter-clockwise, in robot frame.
    Wheel order: FL, FR, RL, RR."""
    speeds = [vx + vy + wz,    # wheel1: front right
          vx - vy - wz,    # wheel2: front left
          vx - vy + wz,    # wheel3: rear right
          vx + vy - wz]    # wheel4: rear left
    biggest = max(abs(s) for s in speeds)
    if biggest > MAX_WHEEL:                 # scale all together to keep the direction
        speeds = [s * MAX_WHEEL / biggest for s in speeds]
    for w, s in zip(wheels, speeds):
        w.setVelocity(s)


def stop():
    set_base(0, 0, 0)


def get_pose():
    x, y, _ = gps.getValues()
    yaw = imu.getRollPitchYaw()[2]
    return x, y, yaw


def go_to(tx, ty, tyaw=None):
    """Drive to (tx, ty). If tyaw is None, keep the current heading."""
    if tyaw is None:
        tyaw = get_pose()[2]
    while robot.step(TIME_STEP) != -1:
        x, y, yaw = get_pose()
        dx, dy = tx - x, ty - y
        # world error -> robot frame
        ex = math.cos(yaw) * dx + math.sin(yaw) * dy
        ey = -math.sin(yaw) * dx + math.cos(yaw) * dy
        eyaw = wrap(tyaw - yaw)

        if math.hypot(dx, dy) < POS_TOL and abs(eyaw) < YAW_TOL:
            stop()
            return
        set_base(K_POS * ex, K_POS * ey, K_YAW * eyaw)

def get_color():
    pass


def read_matrix():
    go_to(*CHECKPOINTS["left_south_path"])
    go_to(*(CHECKPOINTS["matrix"]["start"]))
def read_colors(travelled_dist = 0):
    if(not travelled_dist % DISTANCE_BETWEEN_TILES):
        COLOR_MATRIX.append(get_color())
        
robot.step(TIME_STEP)
print("start pose:", get_pose())

stop()
