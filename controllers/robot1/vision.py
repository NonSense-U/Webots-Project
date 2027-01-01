import colorsys
import numpy as np
from hardware import cam, W, H
import os

MIN_SAT = 0.35
MIN_VAL = 0.25

HUE_RANGES = {
    "red": [(0, 20), (340, 360)],
    "yellow": [(40, 75)],
    "green": [(90, 150)],
    "blue": [(200, 260)],
}


def get_frame():
    raw = cam.getImage()
    img = np.frombuffer(raw, np.uint8).reshape((H, W, 4))
    return img[:, :, [2, 1, 0]]


def save_frame(path="frame.png"):
    cam.saveImage(path, 100)


def classify_rgb(r, g, b):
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
    r0, r1, c0, c1 = patch
    region = get_frame()[r0:r1, c0:c1].reshape(-1, 3)
    r, g, b = np.median(region, axis=0)
    return classify_rgb(r, g, b)


def debug_frame(name, patch, point=None, scale=4):
    from PIL import Image, ImageDraw

    img = get_frame()

    r0, r1, c0, c1 = patch
    region = img[r0:r1, c0:c1].reshape(-1, 3)
    med = np.median(region, axis=0)

    print(
        "patch rows", r0, r1,
        "cols", c0, c1,
        "median RGB", med.astype(int),
        "->", classify_rgb(*med)
    )

    if point is not None:
        row, col = point
        print(
            "point", point,
            "RGB", img[row, col],
            "->", classify_rgb(*img[row, col])
        )

    im = Image.fromarray(img)
    d = ImageDraw.Draw(im)

    d.rectangle(
        [c0, r0, c1 - 1, r1 - 1],
        outline=(255, 0, 255)
    )

    if point is not None:
        d.ellipse(
            [col - 1, row - 1, col + 1, row + 1],
            outline=(0, 255, 255)
        )

    im = im.resize(
        (W * scale, H * scale),
        Image.NEAREST
    )

    path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        name
    )

    im.save(path)
    print("saved", path)