from shared.arm import open_gripper, close_centered, move_arm, wait, LIFT_POSES, CLEAR_POESE, SLOT_POSES, POSES, arm, holding
from shared.motion import go_to, settle
from shared.config import DEST_COLOR_MATRIX
import config
from ros import link

cubes_loaded = 0



def pick_cube(x, y, yaw, tries=3):
    go_to(x, y, yaw)
    settle()
    for attempt in range(tries):
        open_gripper()
        move_arm(POSES["front_plate"])
        move_arm(POSES["front_floor"]) 
        settle(10)
        close_centered()
        move_arm(POSES["front_plate"])
        wait(4)
        if holding():
            return True
        print("missed, retry", attempt + 1)
    return False



def stow_cube():
    global cubes_loaded
    if cubes_loaded >= len(SLOT_POSES):
        print("plate is full")
        return False
    slot = cubes_loaded
    move_arm(POSES["over_plate"])          
    move_arm(SLOT_POSES[slot])             
    settle(10)
    open_gripper()                       
    wait(0.5)
    for m in arm:
        m.setVelocity(0.3)                
    move_arm(LIFT_POSES[slot]) 
    for m in arm:
        m.setVelocity(0.8)
    move_arm(POSES["over_plate"]) 
    print("cube", slot, "stowed")
    cubes_loaded += 1
    return True



def handoff_cubes():
    global cubes_loaded
    for slot in range(cubes_loaded):
        go_to(config.HANDOFF_PADS_X,config.PADS_YS[slot], config.DROP_OFF_PADS_YAW)
        open_gripper()                  
        move_arm(SLOT_POSES[slot])
        close_centered()
        move_arm(SLOT_POSES[(slot)%2])
        move_arm(CLEAR_POESE[slot])
        move_arm(POSES["front_plate"])
        open_gripper()
        move_arm(POSES["reset"])
        print("cube", slot, "unloaded")
        cubes_loaded -= 1
        link.send(f'placed:{slot}')
    return True

def place_cube(slot):
    go_to(config.PICKUP_PADS_X,config.PADS_YS[slot], config.PICKUP_PADS_YAW)
    open_gripper()
    move_arm(POSES['front_plate'])
    close_centered()
    move_arm(POSES["reset"])
    go_to(config.DROP_OFF_ZONES_X, config.DROP_OFF_ZONES_YS[DEST_COLOR_MATRIX[slot]], config.ZONES_YAW)
    move_arm(POSES["front_floor"])
    open_gripper()
    move_arm(POSES["reset"])
    print("cube", slot, "dropped off")