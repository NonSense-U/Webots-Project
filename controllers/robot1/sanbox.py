
from arm import arm, fingers, F_MIN, F_MAX, robot, TIME_STEP
from motion import go_to
import config


kb = robot.getKeyboard()
kb.enable(TIME_STEP)

pose = [m.getPositionSensor().getValue() for m in arm]
sel = 1                 # selected joint (0..4)
direction = 0           # -1, 0, +1  (sticky)
SPEED = 0.012           # rad per step -> about 0.35 rad/s at a 32 ms step
f_target = F_MIN        # finger target position
f_dir = 0

print("1-5 joint | W/S move (sticky) | SPACE stop | O/C open/close fingers "
      "| N/M fingers nudge | P print pose")

while robot.step(TIME_STEP) != -1:
    # read every key pressed during this step
    while True:
        k = kb.getKey()
        if k == -1:
            break
        if ord('1') <= k <= ord('5'):
            sel = k - ord('1'); direction = 0
            print("joint", sel + 1)
        elif k == ord('W'):  direction = 1
        elif k == ord('S'):  direction = -1
        elif k == ord(' '):  direction = 0; f_dir = 0
        elif k == ord('O'):  f_target = F_MAX; f_dir = 0
        elif k == ord('C'):  f_target = F_MIN; f_dir = 0
        elif k == ord('N'):  f_dir = 1
        elif k == ord('M'):  f_dir = -1
        elif k == ord('P'):
            print("pose  :", [round(p, 3) for p in pose])
            print("finger:", round(f_target, 4))

    # arm: move the selected joint, clamp to its limits
    m = arm[sel]
    pose[sel] = min(max(pose[sel] + direction * SPEED, m.getMinPosition()),
                    m.getMaxPosition())
    for mot, p in zip(arm, pose):
        mot.setPosition(p)

    # fingers
    f_target = min(max(f_target + f_dir * 0.0003, F_MIN), F_MAX)
    for f in fingers:
        f.setPosition(f_target)