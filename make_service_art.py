#!/usr/bin/env python3
"""Service card artwork — point-cloud renders in the DatumX palette.

Generated rather than sourced: no stock licence, and the visual language matches
the hero canvas exactly. Swap any of these for real project photography later;
the markup and CSS take an <img> either way.
"""
import math, random
from PIL import Image, ImageDraw

W, H, S = 1200, 675, 2                       # S = supersample factor
NAVY = (1, 54, 72)
PALE = (224, 238, 244)
DIM = (163, 196, 210)
TEAL = (18, 187, 180)
TEAL_D = (14, 140, 135)
RED = (198, 58, 51)

random.seed(7)


class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (W * S, H * S), NAVY)
        self.d = ImageDraw.Draw(self.img)

    # ---- primitives, all in 0..1 space ----
    def px(self, x, y, col, size=1.0, alpha=1.0):
        X, Y = x * W * S, y * H * S
        s = max(1.0, size * S)
        c = tuple(int(n + (v - n) * alpha) for v, n in zip(col, NAVY))
        self.d.rectangle([X, Y, X + s, Y + s], fill=c)

    def seg(self, x1, y1, x2, y2, col=PALE, dens=520, size=1.0, jit=0.0035, alpha=1.0):
        n = max(2, int(math.hypot((x2 - x1) * 1.55, y2 - y1) * dens))
        for i in range(n + 1):
            t = i / n
            self.px(x1 + (x2 - x1) * t + random.uniform(-jit, jit),
                    y1 + (y2 - y1) * t + random.uniform(-jit, jit),
                    col, size * random.uniform(.7, 1.3),
                    alpha * random.uniform(.72, 1.0))

    def poly(self, pts, **kw):
        for i in range(len(pts) - 1):
            self.seg(*pts[i], *pts[i + 1], **kw)

    def arc(self, cx, cy, r, a0, a1, ry=None, **kw):
        ry = ry if ry is not None else r
        steps = 90
        prev = None
        for i in range(steps + 1):
            a = a0 + (a1 - a0) * i / steps
            p = (cx + math.cos(a) * r, cy + math.sin(a) * ry)
            if prev:
                self.seg(*prev, *p, **kw)
            prev = p

    def crisp(self, x1, y1, x2, y2, col=TEAL, width=1.6, alpha=1.0):
        c = tuple(int(n + (v - n) * alpha) for v, n in zip(col, NAVY))
        self.d.line([x1 * W * S, y1 * H * S, x2 * W * S, y2 * H * S],
                    fill=c, width=int(width * S))

    def target(self, x, y, r=0.016):
        X, Y = x * W * S, y * H * S
        R = r * W * S
        for a, b in ((-R, -R * .38), (R * .38, R)):
            self.d.line([X + a, Y, X + b, Y], fill=RED, width=int(1.6 * S))
            self.d.line([X, Y + a, X, Y + b], fill=RED, width=int(1.6 * S))
        self.d.ellipse([X - 2.4 * S, Y - 2.4 * S, X + 2.4 * S, Y + 2.4 * S], fill=RED)

    def scatter(self, x0, y0, x1, y1, n, col, size=1.0, alpha=.5):
        for _ in range(n):
            self.px(random.uniform(x0, x1), random.uniform(y0, y1),
                    col, size * random.uniform(.6, 1.2), alpha * random.uniform(.3, 1.0))

    def save(self, path):
        self.img.resize((W, H), Image.LANCZOS).save(path, optimize=True)


def tripod(c, x, y, h=.10, col=PALE):
    """Instrument on a tripod, feet at y, head at y-h."""
    for dx in (-.045, 0, .045):
        c.seg(x, y - h, x + dx, y, col, dens=460, size=1.0)
    c.seg(x - .022, y - h, x + .022, y - h, col, size=1.1)
    c.seg(x - .016, y - h, x - .016, y - h - .045, col, size=1.1)
    c.seg(x + .016, y - h, x + .016, y - h - .045, col, size=1.1)
    c.seg(x - .016, y - h - .045, x + .016, y - h - .045, col, size=1.1)
    c.arc(x, y - h - .022, .011, 0, 2 * math.pi, ry=.017, col=TEAL, dens=520, size=1.0)


# ============================================================ 01 Reality Capture
def reality_capture():
    c = Canvas()
    G = .82
    c.seg(.02, G, .98, G, DIM, size=1.2)

    # building elevation, right of frame
    bx0, bx1, top = .46, .93, .17
    c.poly([(bx0, G), (bx0, .34), (.62, .34), (.62, top), (bx1, top), (bx1, G)], size=1.2)
    y = .38
    while y < G:
        c.seg(bx0 + .006, y, bx1 - .006, y, PALE, dens=430, size=.85, alpha=.75)
        y += .052
    x = bx0 + .052
    while x < bx1:
        c.seg(x, .34 if x < .62 else top, x, G, DIM, dens=380, size=.7, alpha=.6)
        x += .052
    c.scatter(bx0, top, bx1, G, 700, PALE, .9, .22)

    # scanner sweeping the face
    sx, sy = .17, G
    tripod(c, sx, sy)
    hx, hy = sx, sy - .122
    for r in (.09, .15, .21, .27, .33):
        c.arc(hx, hy, r, -0.95, 0.95, ry=r * 1.5, col=TEAL, dens=300, size=.8,
              alpha=.80 - r * .9, jit=.002)
    for ty in (top + .02, .30, .52, G - .015):
        c.crisp(hx, hy, bx0 - .005, ty, TEAL, 1.2, .45)

    c.target(.62, top)
    c.target(bx1, G)
    return c


# ============================================================ 02 Scan-to-BIM
def scan_to_bim():
    c = Canvas()
    M = .50                                   # the transition line

    def section(x0, x1, cloud):
        """Same building section drawn twice: raw cloud left, clean model right."""
        slabs = [.24, .42, .60, .78]
        col = PALE if cloud else TEAL
        for sy in slabs:
            if cloud:
                c.seg(x0, sy, x1, sy, col, dens=560, size=1.5, jit=.009)
                c.seg(x0, sy + .022, x1, sy + .022, DIM, dens=460, size=.9, jit=.006, alpha=.7)
            else:
                c.crisp(x0, sy, x1, sy, col, 1.8)
                c.crisp(x0, sy + .022, x1, sy + .022, col, 1.2, .6)
                c.crisp(x0, sy, x0, sy + .022, col, 1.2, .6)
                c.crisp(x1, sy, x1, sy + .022, col, 1.2, .6)
        for cx in (x0 + (x1 - x0) * f for f in (.16, .5, .84)):
            if cloud:
                c.seg(cx, .24, cx, .80, col, dens=520, size=1.5, jit=.009)
                c.seg(cx + .022, .24, cx + .022, .80, DIM, dens=460, size=.9, jit=.006, alpha=.7)
            else:
                c.crisp(cx, .24, cx, .80, col, 1.8)
                c.crisp(cx + .022, .24, cx + .022, .80, col, 1.2, .6)
                c.crisp(cx, .24, cx + .022, .24, col, 1.2, .6)
        # a duct run threading the section
        dy = .335
        if cloud:
            c.seg(x0, dy, x1, dy, DIM, dens=500, size=.9, jit=.007, alpha=.8)
            c.seg(x0, dy + .030, x1, dy + .030, DIM, dens=500, size=.9, jit=.007, alpha=.8)
        else:
            c.crisp(x0, dy, x1, dy, TEAL, 1.4, .85)
            c.crisp(x0, dy + .030, x1, dy + .030, TEAL, 1.4, .85)
            for k in range(6):
                fx = x0 + (x1 - x0) * (k + .5) / 6
                c.crisp(fx, dy, fx, dy + .030, TEAL, 1.0, .5)
        if cloud:
            c.scatter(x0, .20, x1, .84, 700, DIM, 1.0, .22)

    section(.05, M - .035, True)
    section(M + .035, .95, False)
    c.crisp(M, .10, M, .90, RED, 1.6, .9)
    for k in range(9):
        yy = .16 + k * .085
        c.crisp(M - .022, yy, M + .022, yy, RED, 1.2, .55)
    c.target(M - .035, .42)
    c.target(M + .035, .42)
    return c


# ============================================================ 03 Engineering Surveying
def engineering_surveying():
    c = Canvas()
    # nested contour rings — a survey of ground rather than a building
    for i, r in enumerate([.09, .16, .23, .30, .37]):
        pts, n = [], 120
        for k in range(n + 1):
            a = k / n * 2 * math.pi
            wob = 1 + .13 * math.sin(a * 3 + i * .5) + .06 * math.sin(a * 5 - i)
            pts.append((.60 + math.cos(a) * r * wob, .52 + math.sin(a) * r * wob * .62))
        c.poly(pts, col=DIM if i % 2 else PALE, dens=300, size=1.15,
               jit=.0025, alpha=.55 + i * .07)

    # traverse between control stations
    stations = [(.17, .74), (.40, .26), (.78, .30), (.88, .70), (.46, .82)]
    for i in range(len(stations)):
        a, b = stations[i], stations[(i + 1) % len(stations)]
        c.crisp(*a, *b, TEAL, 1.8, .95)
    for sx, sy in stations:
        c.target(sx, sy, .014)

    tripod(c, .17, .74, h=.11)
    # levelling staff
    c.seg(.885, .70, .885, .46, PALE, dens=520, size=1.2)
    for k in range(9):
        yy = .47 + k * .026
        c.seg(.877, yy, .893, yy, RED if k % 2 else DIM, dens=520, size=1.0)
    return c


# ============================================================ 04 Digital Surveying
def digital_surveying():
    c = Canvas()
    ROWS, COLS = 11, 17

    def node(i, j):
        t, u = i / (ROWS - 1), j / (COLS - 1)
        persp = .62 + t * .38                      # rows widen toward the viewer
        x = .5 + (u - .5) * persp * 1.24
        y = .26 + pow(t, 1.55) * .58
        z = (math.sin(u * 4.1 + t * 2.6 + 1.1) * .58
             + math.sin(u * 7.3 - t * 4.2 + .4) * .34
             + math.sin(u * 1.7 + t * 6.1) * .46
             + math.sin(u * 12.0 + t * 3.3) * .16)
        return x, y - z * .092 * (1 - t * .30)

    for i in range(ROWS):
        for j in range(COLS):
            p = node(i, j)
            a = .42 + i / ROWS * .55
            if j < COLS - 1:
                c.crisp(*p, *node(i, j + 1), TEAL, 1.2, a * .8)
            if i < ROWS - 1:
                c.crisp(*p, *node(i + 1, j), TEAL, 1.2, a * .8)
            if i < ROWS - 1 and j < COLS - 1:      # the triangulation
                c.crisp(*p, *node(i + 1, j + 1), TEAL_D, .8, a * .35)
            c.px(*p, TEAL if (i + j) % 4 == 0 else PALE, 2.0, min(1, a + .3))

    # extruded blocks sitting on the mesh
    for j, i, h in ((4, 7, .17), (8, 5, .24), (12, 8, .14)):
        bx, by = node(i, j)
        w = .042
        c.poly([(bx - w, by), (bx - w, by - h), (bx + w, by - h), (bx + w, by)],
               col=PALE, dens=440, size=1.5, jit=.002)
        c.crisp(bx - w, by - h, bx + w, by - h, TEAL, 1.8, 1.0)
    c.target(*node(4, 8), .013)
    c.scatter(.04, .18, .96, .90, 420, PALE, .9, .14)
    return c


# ============================================================ 05 Inspection Services
def inspection_services():
    c = Canvas()
    fx0, fx1, ftop, G = .30, .90, .12, .92
    c.poly([(fx0, G), (fx0, ftop), (fx1, ftop), (fx1, G)], size=1.3)

    cols, rows = 6, 9
    for r in range(rows):
        for k in range(cols):
            x = fx0 + .028 + (fx1 - fx0 - .056) * k / cols
            y = ftop + .035 + (G - ftop - .07) * r / rows
            w = (fx1 - fx0 - .056) / cols * .74
            h = (G - ftop - .07) / rows * .70
            c.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)],
                   col=DIM, dens=330, size=1.15, jit=.002, alpha=.85)

    # drone working the face
    dx, dy = .145, .26
    c.poly([(dx - .030, dy - .017), (dx + .030, dy - .017),
            (dx + .030, dy + .017), (dx - .030, dy + .017), (dx - .030, dy - .017)],
           size=1.1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            c.seg(dx + sx * .026, dy + sy * .012, dx + sx * .062, dy + sy * .030,
                  PALE, dens=460, size=.9)
            c.arc(dx + sx * .062, dy + sy * .030, .030, 0, 2 * math.pi,
                  ry=.009, col=DIM, dens=300, size=.7, alpha=.7)
    c.arc(dx, dy + .026, .010, 0, 2 * math.pi, ry=.015, col=TEAL, dens=460, size=.9)

    # inspection cone onto the façade
    for t in range(420):
        u = random.random()
        v = random.random()
        px_ = dx + (fx0 - dx) * v
        py_ = dy + .030 + ((ftop + .10 + (G - ftop - .22) * u) - dy - .030) * v
        c.px(px_, py_, TEAL, 1.7, .16 + (1 - v) * .42)
    c.crisp(dx + .03, dy + .04, fx0 - .004, ftop + .10, TEAL, 1.4, .6)
    c.crisp(dx + .03, dy + .04, fx0 - .004, G - .12, TEAL, 1.4, .6)

    # located defects
    for px_, py_ in ((.47, .34), (.66, .58), (.79, .26), (.55, .78)):
        c.target(px_, py_, .014)
        c.arc(px_, py_, .040, 0, 2 * math.pi, ry=.040 * 1.55, col=RED, dens=260, size=1.1, alpha=.7)
    return c


SCENES = {
    "svc-reality-capture": reality_capture,
    "svc-scan-to-bim": scan_to_bim,
    "svc-engineering-surveying": engineering_surveying,
    "svc-digital-surveying": digital_surveying,
    "svc-inspection-services": inspection_services,
}

if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "img"
    os.makedirs(out, exist_ok=True)
    for name, fn in SCENES.items():
        fn().save(f"{out}/{name}.png")
        print("wrote", f"{out}/{name}.png")
