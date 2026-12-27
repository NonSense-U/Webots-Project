from shared.hardware import robot, TIME_STEP, stop, get_pose
from shared.motion import go_to
from arm import stow_cube, pick_from_pad, deliver
import config
import shared.config as shared
from ros import link


for _ in range(4):
    slot = int(link.wait_for('placed'))
    pick_from_pad(slot)
    deliver(slot)
    link.send(f'ready:{slot}')

go_to(0,0,0)

while robot.step(TIME_STEP) != -1:
    stop()     