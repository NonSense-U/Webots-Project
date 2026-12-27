from shared.arm import open_gripper, close_centered, move_arm, wait, LIFT_POSES, SLOT_POSES, POSES, arm
from shared.motion import go_to, settle
import config
import math
from ros import link

cubes_loaded = 0


PADS_Z = 0.147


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

def unload_cubes():
    global cubes_loaded
    for slot in range(cubes_loaded):
        go_to(- config.X_OFFSET, config.PADS_YS[slot], config.DELIVER_PADS_YAW)
        open_gripper() 
        move_arm(SLOT_POSES[slot]) 
        close_centered()
        for m in arm:
            m.setVelocity(0.3)             
        move_arm(POSES["front_plate"])  
        for m in arm:
            m.setVelocity(0.8)
        move_arm(POSES["front_plate"])
        open_gripper()
        print("cube", slot, "unloaded")
        cubes_loaded -= 1
    return True

def pick_from_pad(slot):
    go_to(config.PICKUP_PADS_X, config.PADS_YS[slot], config.PICKUP_PADS_YAW)
    open_gripper()            
    move_arm(POSES["front_floor"])
    close_centered()
    move_arm(POSES["front_plate"]) 
    print("cube", slot, "holding")
    return True

def deliver(slot):
    go_to(config.DELIVER_PADS_X, config.PADS_YS[slot], config.DELIVER_PADS_YAW)
    move_arm(POSES["front_floor"])
    open_gripper()
    move_arm(POSES["reset"])
    print("cube", slot, "delivered")
    return True