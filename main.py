"""Wordless sight gag: the guard dog boosts the raccoon to the snacks.

Drawn from scratch with filled shapes on a pixel canvas and encoded as
PNG with zlib/struct. No text anywhere; the joke is the dog's proud
grin while it holds the intruder up to the cookie jar.
"""

import math
import os
import struct
import zlib

W = H = 1024
INK = (58, 40, 32)
px = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(color)


def ellipse(cx, cy, rx, ry, color, outline=0):
    if outline:
        ellipse(cx, cy, rx + outline, ry + outline, INK)
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        for x in range(cx - dx, cx + dx + 1):
            put(x, y, color)


def circle(cx, cy, r, color, outline=0):
    ellipse(cx, cy, r, r, color, outline)


def line(x0, y0, x1, y1, width, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        circle(x, y, width, color)


def poly(points, color):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        hits = []
        for (ax, ay), (bx, by) in zip(points, points[1:] + points[:1]):
            if ay != by and min(ay, by) <= y < max(ay, by):
                hits.append(ax + (bx - ax) * (y - ay) / (by - ay))
        hits.sort()
        for a, b in zip(hits[::2], hits[1::2]):
            for x in range(int(a), int(b) + 1):
                put(x, y, color)


def arc(cx, cy, r, a0, a1, width, color):
    steps = 60
    for s in range(steps + 1):
        a = a0 + (a1 - a0) * s / steps
        circle(int(cx + r * math.cos(a)), int(cy + r * math.sin(a)), width, color)


def cookie(cx, cy, r):
    circle(cx, cy, r, (214, 154, 92), 5)
    for dx, dy in [(-.4, -.3), (.3, -.45), (0, .1), (-.35, .4), (.45, .35)]:
        circle(cx + int(dx * r), cy + int(dy * r), max(4, r // 6), (96, 58, 34))


def scene():
    rect(0, 0, W, 700, (250, 226, 178))          # kitchen wall
    rect(0, 700, W, H, (196, 140, 96))           # floor
    for x in range(0, W, 128):
        rect(x, 700, x + 6, H, (172, 118, 78))
    # window with moon: it is a night raid
    rect(70, 80, 300, 330, (70, 96, 150))
    rect(70, 80, 300, 96, INK); rect(70, 314, 300, 330, INK)
    rect(70, 80, 86, 330, INK); rect(284, 80, 300, 330, INK)
    rect(177, 80, 193, 330, INK)
    circle(240, 150, 34, (250, 240, 200))
    circle(224, 140, 30, (70, 96, 150))
    for sx, sy in [(120, 130), (150, 240), (255, 265)]:
        circle(sx, sy, 6, (255, 248, 210))
    # counter + cabinets on the right
    rect(600, 470, W, 512, (140, 92, 60))
    rect(620, 512, W, 880, (112, 160, 150))
    for x in (700, 850):
        rect(x, 545, x + 120, 720, (96, 142, 132))
        circle(x + 100, 635, 9, (240, 200, 90), 3)
    # open cookie jar on the counter, lid tipped beside it
    rect(800, 330, 950, 472, (190, 220, 228))
    rect(800, 330, 950, 352, INK)
    cookie(845, 405, 38); cookie(905, 430, 34); cookie(878, 368, 32)
    ellipse(985, 462, 42, 14, (200, 70, 60), 4)
    # snack pile spilling toward the edge
    cookie(735, 448, 30); cookie(672, 458, 24)
    circle(640, 452, 26, (244, 170, 190), 5)     # donut
    circle(640, 452, 10, (140, 92, 60))
    # paw-print trail across the floor
    for i, (x, y) in enumerate([(120, 940), (215, 905), (310, 945)]):
        ellipse(x, y, 20, 15, (150, 104, 68))
        for dx in (-18, 0, 18):
            circle(x + dx, y - 24, 7, (150, 104, 68))

    gold, cream, dark = (232, 168, 84), (252, 230, 190), (176, 112, 52)
    # wagging tail with motion arcs
    line(300, 800, 185, 700, 26, gold)
    circle(180, 695, 30, cream, 5)
    arc(210, 760, 95, 2.6, 3.6, 6, (200, 150, 90))
    arc(210, 760, 130, 2.7, 3.5, 6, (200, 150, 90))
    # hind legs + big feet, standing upright like staff
    ellipse(395, 855, 62, 95, gold, 6)
    ellipse(510, 855, 62, 95, gold, 6)
    ellipse(380, 955, 78, 30, cream, 6)
    ellipse(525, 955, 78, 30, cream, 6)
    # round proud belly
    ellipse(455, 690, 165, 205, gold, 7)
    ellipse(470, 725, 105, 150, cream)
    # front legs raised, paws cupped as a step for the raccoon
    line(545, 620, 660, 520, 34, gold)
    line(520, 665, 645, 575, 34, gold)
    ellipse(672, 512, 48, 30, cream, 6)
    ellipse(657, 568, 48, 30, cream, 6)
    # head: huge, beaming, tongue out
    ellipse(330, 430, 52, 110, dark, 6)          # floppy ears
    ellipse(565, 430, 52, 110, dark, 6)
    circle(448, 420, 148, gold, 7)
    ellipse(470, 485, 92, 68, cream)             # muzzle
    ellipse(512, 452, 34, 24, INK)               # nose
    arc(455, 480, 62, 0.25, 2.2, 7, INK)         # grin
    ellipse(500, 548, 30, 46, (244, 130, 150), 5)  # tongue
    line(500, 515, 500, 575, 4, (214, 96, 120))
    arc(385, 395, 34, 3.3, 6.1, 8, INK)          # happy shut eyes
    arc(505, 385, 34, 3.3, 6.1, 8, INK)
    circle(345, 480, 26, (246, 170, 150))        # blush
    # red guard collar with a shiny badge (no lettering)
    arc(448, 545, 105, 0.35, 2.75, 17, (200, 60, 55))
    circle(520, 622, 24, (250, 205, 80), 5)
    circle(520, 622, 10, (240, 175, 50))

    # the raccoon, standing on the dog's paws, reaching into the jar
    grey, light = (140, 140, 150), (225, 225, 228)
    # ringed tail curling behind
    line(640, 470, 565, 545, 24, grey)
    for t in (0.25, 0.55, 0.85):
        circle(int(640 - 75 * t), int(470 + 75 * t), 25, INK if t < 0.8 else light)
    ellipse(690, 430, 72, 92, grey, 6)           # body
    ellipse(700, 455, 42, 58, light)
    ellipse(665, 522, 34, 18, grey, 5)           # feet on the paws
    ellipse(720, 500, 34, 18, grey, 5)
    line(745, 400, 830, 350, 20, grey)           # arm into the jar
    circle(838, 346, 20, light, 5)
    line(650, 420, 590, 470, 18, grey)           # other arm hugging loot
    cookie(578, 482, 30)
    poly([(640, 300), (612, 238), (672, 262)], grey)   # pointy ears
    poly([(745, 292), (772, 232), (712, 258)], grey)
    circle(692, 330, 76, light, 6)               # head
    ellipse(692, 322, 74, 34, INK)               # bandit mask
    circle(665, 320, 13, (255, 255, 255)); circle(665, 320, 6, INK)
    circle(720, 320, 13, (255, 255, 255)); circle(720, 320, 6, INK)
    ellipse(692, 372, 20, 14, INK)               # nose
    arc(692, 378, 30, 0.4, 2.6, 6, INK)          # smug grin
    circle(632, 372, 24, light, 4)               # stuffed cheek
    # crumbs and a dropped cookie: evidence nobody is guarding
    cookie(700, 950, 34)
    for cx, cy in [(640, 905), (770, 915), (815, 965)]:
        circle(cx, cy, 8, (176, 118, 66))
    # sparkles of mutual delight
    for cx, cy, r in [(250, 300, 22), (620, 200, 18), (905, 250, 20)]:
        poly([(cx, cy - r), (cx + r // 4, cy - r // 4), (cx + r, cy),
              (cx + r // 4, cy + r // 4), (cx, cy + r), (cx - r // 4, cy + r // 4),
              (cx - r, cy), (cx - r // 4, cy - r // 4)], (250, 205, 80))


def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(
            ">I", zlib.crc32(body) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    scene()
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.png"), "wb") as fh:
        fh.write(png_bytes())


if __name__ == "__main__":
    main()
