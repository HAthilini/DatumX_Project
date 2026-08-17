#!/usr/bin/env python3
"""Circular artwork for the MAP / MEASURE / MODEL / MANAGE panels on the home page.

Square renders, masked into the organic blob shape by CSS. Content is kept well
inside an inscribed circle so nothing important is clipped by the mask.
"""
import math, random, os, sys
import make_service_art as M

M.W = M.H = 900                      # square; Canvas reads these at call time
Canvas = M.Canvas
PALE, DIM, TEAL, TEAL_D, RED = M.PALE, M.DIM, M.TEAL, M.TEAL_D, M.RED

random.seed(19)

C = .5                               # centre
SAFE = .40                           # keep art inside this radius


def ring(c, r, col=DIM, alpha=.35, dens=250, size=.9):
    c.arc(C, C, r, 0, 2 * math.pi, ry=r, col=col, dens=dens, size=size, alpha=alpha, jit=.002)


# ------------------------------------------------------------------ MAP
def map_circle():
    c = Canvas()
    # contoured ground, read from above
    for i, r in enumerate([.09, .15, .21, .27, .33]):
        pts, n = [], 130
        for k in range(n + 1):
            a = k / n * 2 * math.pi
            wob = 1 + .16 * math.sin(a * 3 + i * .6) + .08 * math.sin(a * 5 - i * 1.3)
            pts.append((C + math.cos(a) * r * wob, C + math.sin(a) * r * wob * .86))
        c.poly(pts, col=PALE if i % 2 else DIM, dens=270, size=1.15,
               jit=.0022, alpha=.55 + i * .07)
    # grid graticule
    for k in range(-3, 4):
        o = k * .10
        c.crisp(C - .40, C + o, C + .40, C + o, TEAL, 1.0, .22)
        c.crisp(C + o, C - .40, C + o, C + .40, TEAL, 1.0, .22)
    # traverse between stations
    st = [(.26, .70), (.36, .28), (.72, .34), (.78, .68), (.50, .80)]
    for i in range(len(st)):
        c.crisp(*st[i], *st[(i + 1) % len(st)], TEAL, 2.2, 1.0)
    for s in st:
        c.target(*s, .020)
    return c


# ------------------------------------------------------------------ MEASURE
def measure_circle():
    c = Canvas()
    G = .72
    c.seg(.16, G, .84, G, DIM, size=1.2)
    # the face being measured
    c.poly([(.50, G), (.50, .28), (.78, .28), (.78, G)], size=1.3)
    y = .32
    while y < G:
        c.seg(.506, y, .774, y, PALE, dens=420, size=1.05, alpha=.85)
        y += .052
    c.scatter(.50, .28, .78, G, 460, PALE, .9, .24)

    # scanner sweeping it
    sx, sy = .26, G
    M.tripod(c, sx, sy, h=.12)
    hx, hy = sx, sy - .142
    for r in (.07, .12, .17, .22):
        c.arc(hx, hy, r, -1.0, 1.0, ry=r * 1.35, col=TEAL, dens=280,
              size=1.0, alpha=.95 - r * 1.1, jit=.002)
    for ty in (.30, .46, .60, G - .015):
        c.crisp(hx, hy, .495, ty, TEAL, 1.3, .6)
    # a dimension line, because this panel is about measuring
    c.crisp(.50, .23, .78, .23, RED, 1.6, .95)
    c.crisp(.50, .20, .50, .26, RED, 1.6, .95)
    c.crisp(.78, .20, .78, .26, RED, 1.6, .95)
    c.target(.78, .28, .016)
    return c


# ------------------------------------------------------------------ MODEL
def model_circle():
    c = Canvas()
    # isometric frame: slabs, columns, a duct run — a BIM model, not a box
    def iso(x, y, z):
        return (C + (x - y) * .159, C * 1.06 + (x + y) * .084 - z * .151)

    lv = (0, .95, 1.90)
    for k, z in enumerate(lv):
        corners = [iso(0, 0, z), iso(2, 0, z), iso(2, 2, z), iso(0, 2, z), iso(0, 0, z)]
        for i in range(4):
            c.crisp(*corners[i], *corners[i + 1], TEAL, 2.0, .95 - k * .12)
        for g in (0.667, 1.333):                      # slab grid
            c.crisp(*iso(g, 0, z), *iso(g, 2, z), TEAL, 1.1, .42)
            c.crisp(*iso(0, g, z), *iso(2, g, z), TEAL, 1.1, .42)
    for x in (0, 1, 2):
        for y in (0, 1, 2):
            c.crisp(*iso(x, y, lv[0]), *iso(x, y, lv[2]), PALE, 1.8, .8)
    # duct run threading the middle level
    c.crisp(*iso(.2, 1.0, 1.35), *iso(1.8, 1.0, 1.35), RED, 2.0, .9)
    c.crisp(*iso(1.8, 1.0, 1.35), *iso(1.8, 1.8, 1.35), RED, 2.0, .9)
    # ghost of the point cloud the model came from
    for _ in range(2600):
        x, y = random.uniform(0, 2), random.uniform(0, 2)
        z = random.choice(lv) + random.uniform(-.03, .03)
        c.px(*iso(x, y, z), DIM, 1.4, .40)
    c.target(*iso(2, 2, lv[2]), .016)
    return c


# ------------------------------------------------------------------ MANAGE
def manage_circle():
    c = Canvas()
    # the asset, in plan
    c.poly([(.28, .66), (.28, .36), (.72, .36), (.72, .66), (.28, .66)], size=1.3)
    for x in (.39, .50, .61):
        c.seg(x, .36, x, .66, DIM, dens=380, size=.85, alpha=.6)
    for y in (.46, .56):
        c.seg(.28, y, .72, y, DIM, dens=380, size=.85, alpha=.6)

    # monitored assets reporting in over time
    nodes = [(.20, .24), (.50, .16), (.80, .26), (.86, .58), (.68, .82), (.34, .84), (.16, .56)]
    for n in nodes:
        c.crisp(*n, .50, .51, TEAL, 1.2, .45)
    for i, n in enumerate(nodes):
        c.arc(*n, .030, 0, 2 * math.pi, ry=.030, col=TEAL, dens=300, size=1.0, alpha=.9)
        if i % 3 == 0:
            c.target(*n, .014)
        else:
            c.px(n[0], n[1], TEAL, 4.0, 1.0)
    # revision history — the same survey, repeated
    for k, r in enumerate([.375, .405, .435]):
        ring(c, r, TEAL_D, .18 + k * .10, dens=220, size=.9)
    c.px(.50, .51, RED, 6.0, 1.0)
    return c


SCENES = {
    "circle-map": map_circle,
    "circle-measure": measure_circle,
    "circle-model": model_circle,
    "circle-manage": manage_circle,
}

if __name__ == "__main__":
    from PIL import Image
    out = sys.argv[1] if len(sys.argv) > 1 else "img"
    os.makedirs(out, exist_ok=True)
    for name, fn in SCENES.items():
        p = f"{out}/{name}.png"
        fn().save(p)
        im = Image.open(p).convert("RGB").quantize(colors=96, dither=Image.Dither.NONE)
        im.save(p, optimize=True)
        print("wrote", p, f"{os.path.getsize(p)//1024}K")
