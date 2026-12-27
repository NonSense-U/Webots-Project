import colorsys
import numpy as np
from hardware import cam, W, H
import os

# ---- tunable thresholds (check them against real pixel values) ----
MIN_SAT = 0.35          # below this -> gray (floor, platform, cube pad)
MIN_VAL = 0.25          # below this -> black (the lines)
HUE_RANGES = {          # degrees; red wraps around 0
    "red":    [(0, 20), (340, 360)],
    "yellow": [(40, 75)],
    "green":  [(90, 150)],
    "blue":   [(200, 260)],
}

# region of the image sampled by get_color(): (row0, row1, col0, col1)
# this is a first guess for the camera pitched at 0.8 rad -- adjust it
# TILE_PATCH = (78, 98, 54, 74)
# CUBE_PATCH = (60, 70, 59, 69)

def get_frame():
    """Current camera image as an HxWx3 RGB uint8 array."""
    raw = cam.getImage()                                  # BGRA bytes
    img = np.frombuffer(raw, np.uint8).reshape((H, W, 4))
    return img[:, :, [2, 1, 0]]


def save_frame(path="frame.png"):
    """Debug helper: write the current frame to disk."""
    cam.saveImage(path, 100)


# ---------- single colour (scalar) ----------
def classify_rgb(r, g, b):
    """Name of one RGB colour: red/yellow/green/blue/black/gray/unknown."""
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    if v < MIN_VAL:
        return "black"
    if s < MIN_SAT:
        return "gray"
    deg = h * 360
    for name, ranges in HUE_RANGES.items():
        for lo, hi in ranges:
            if lo <= deg <= hi:
                return name
    return "unknown"


def get_color(patch):
    """Colour of the middle of a small patch (median ignores stray pixels)."""
    r0, r1, c0, c1 = patch
    region = get_frame()[r0:r1, c0:c1].reshape(-1, 3)
    r, g, b = np.median(region, axis=0)
    return classify_rgb(r, g, b)



def debug_frame(name, patch, point=None, scale=4):
    """Save the camera image with the test patch (and optional point) drawn on it,
    and print the colour values found there."""
    from PIL import Image, ImageDraw          # pip install pillow
    img = get_frame()

    r0, r1, c0, c1 = patch
    region = img[r0:r1, c0:c1].reshape(-1, 3)
    med = np.median(region, axis=0)
    print("patch rows", r0, r1, "cols", c0, c1,
          "median RGB", med.astype(int), "->", classify_rgb(*med))

    if point is not None:                      # (row, col)
        row, col = point
        print("point", point, "RGB", img[row, col], "->", classify_rgb(*img[row, col]))

    im = Image.fromarray(img)
    d = ImageDraw.Draw(im)
    d.rectangle([c0, r0, c1 - 1, r1 - 1], outline=(255, 0, 255))   # patch in magenta
    if point is not None:
        d.ellipse([col - 1, row - 1, col + 1, row + 1], outline=(0, 255, 255))
    im = im.resize((W * scale, H * scale), Image.NEAREST)          # easier to see

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), name)
    im.save(path)
    print("saved", path)