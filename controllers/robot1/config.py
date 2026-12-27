import math

TILE_XS = [2.2 - i * 0.2 for i in range(8)]
CUBES_XS = [2.2 - i * 0.2 for i in range(4)]
PADS_YS = [0.6 -i * 0.4 for i in range(4)]
DROP_OFF_ZONES_YS = {
    "blue" : 1.8,
    "green" : 0.6,
    "red" : -0.6,
    "yellow" : -1.8
}

MATRIX_Y = -1.6
CUBES_Y = 1.6

HANDOFF_PADS_X = 1.3
PICKUP_PADS_X = -1.3
DROP_OFF_ZONES_X = -1.5

LOADED = False
COUNT = 0
TRANSACTION = False

MATRIX_YAW = -math.pi / 2
CUBES_YAW = math.pi/2
ZONES_YAW = math.pi
DROP_OFF_PADS_YAW = math.pi
PICKUP_PADS_YAW = 0

TILE_PATCH = (78, 98, 54, 74)
CUBE_PATCH = (69, 79, 57, 67)

DISTANCE_BETWEEN_TILES = 0.19
CHECKPOINTS = {
    "handoff_point" : [1.3, 0, math.pi],
    "pickup_point" : [-1.3, 0, 0],
    "starting_point" : [1.5, 0],
    "left_south_path" : [1.3, -1.6],
    "right_south_path" : [1.3, 1.6],
    "left_north_path" : [-1.35, -1.8],
    "right_north_path" : [-1.35, 1.8],
    "yellow_landing_zone" : [-1.35, -1.8, math.pi],
    "red_landing_zone" : [-1.35, -0.6, math.pi],
    "blue_landing_zone" : [-1.35, 0.6, math.pi],
    "green_landing_zone" : [-1.35, 1.8, math.pi],

}