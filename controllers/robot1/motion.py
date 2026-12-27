from shared.hardware import get_pose
from shared.motion import  go_to, settle
from config import CHECKPOINTS

def go_to_start():
    x, y, yaw = get_pose()
    print(x,y,yaw)
    if(x>0):
        if(y<0):
            print('left_south_path')
            go_to(*CHECKPOINTS['left_south_path'])
        else:
            print('right_south_path')
            go_to(*CHECKPOINTS['right_south_path'])
    else:
        if(y<0):
            print('south + left_north_path')
            go_to(*CHECKPOINTS['left_north_path'])
            go_to(*CHECKPOINTS['left_south_path'])
        else:
            print('left_south_path')
            go_to(*CHECKPOINTS['right_north_path'])
            go_to(*CHECKPOINTS['right_south_path'])
    print('starting_point')
    go_to(*CHECKPOINTS['starting_point'])