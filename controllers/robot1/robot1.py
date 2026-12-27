from shared.hardware import robot, TIME_STEP, stop, get_pose
from motion import go_to, settle, go_to_start
from vision import get_color, debug_frame
from arm import stow_cube, handoff_cubes, pick_cube, place_cube
import config
import shared.config as shared
from ros import link

COLOR_MATRIX = []

def read_matrix():
    go_to(*config.CHECKPOINTS['left_south_path'])
    for i, x in enumerate(config.TILE_XS):
        go_to(x, config.MATRIX_Y, config.MATRIX_YAW)
        color = get_color(config.TILE_PATCH)
        if(i < 4):
            shared.SRC_COLOR_MATRIX.append(color)
        else:
            shared.DEST_COLOR_MATRIX.append(color)
    print(shared.SRC_COLOR_MATRIX, shared.DEST_COLOR_MATRIX)
    go_to_start()

def read_cubes():
    go_to(*config.CHECKPOINTS['right_south_path'])
    for i, x in enumerate(config.CUBES_XS):
        go_to(x, config.CUBES_Y, config.CUBES_YAW)
        color = get_color(config.CUBE_PATCH)
        shared.CUBE_COLOR_MATRIX.append(color)
    print(shared.CUBE_COLOR_MATRIX)

robot.step(TIME_STEP)

read_matrix()
read_cubes()

for i in range(4):
    color = shared.SRC_COLOR_MATRIX[i]
    cube_pos = shared.CUBE_COLOR_MATRIX.index(color)
    if(pick_cube(config.CUBES_XS[cube_pos], config.CUBES_Y, config.CUBES_YAW)):
        stow_cube()

handoff_cubes()
stop()

go_to(*config.CHECKPOINTS["left_south_path"])
go_to(*config.CHECKPOINTS["left_north_path"])

for _ in range(4):
    slot = int(link.wait_for('ready'))
    place_cube(slot)

go_to_start()

while robot.step(TIME_STEP) != -1:
    stop()     