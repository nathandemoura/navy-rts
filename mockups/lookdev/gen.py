"""Look-dev stills for the naval RTS.
Draws ONE battle (same map, same units, same moment) in four art directions.
Outputs, per style:  out/<style>-water.png  (depth-shaded sea, upscaled in the page)
                     out/<style>-scene.svg  (land, contours, units, effects; no text)
Run: python3 gen.py
"""
import math, zlib, struct, os
import numpy as np

W, H = 1600, 1000
OUT = os.path.join(os.path.dirname(__file__), "out")
RNG = np.random.default_rng(7)

# ---------------------------------------------------------------- helpers
def f(v):  # compact number
    return f"{v:.1f}".rstrip("0").rstrip(".")

def pts(p):
    return " ".join(f"{f(x)},{f(y)}" for x, y in p)

def pathd(p, close=True):
    s = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in p)
    return s + ("Z" if close else "")

def blob(cx, cy, r, seed, rough=0.25, n=80, sx=1.0, sy=1.0):
    g = np.random.default_rng(seed)
    ph = g.uniform(0, 6.28, 5); amp = g.uniform(0.3, 1, 5); fr = [2, 3, 5, 7, 11]
    out = []
    for i in range(n):
        a = i / n * 2 * math.pi
        k = sum(amp[j] * math.sin(fr[j] * a + ph[j]) / (j + 1) for j in range(5))
        rr = r * (1 + rough * k * 0.6)
        out.append((cx + math.cos(a) * rr * sx, cy + math.sin(a) * rr * sy))
    return out

def rot(p, ang, x, y):
    c, s = math.cos(ang), math.sin(ang)
    return [(x + px * c - py * s, y + px * s + py * c) for px, py in p]

def chaikin(p, it=2, closed=False):
    for _ in range(it):
        q = []
        rng = range(len(p)) if closed else range(len(p) - 1)
        for i in rng:
            a, b = p[i], p[(i + 1) % len(p)]
            q += [(a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75)]
        p = q if closed else [p[0]] + q + [p[-1]]
    return p

def write_png(path, rgb):
    h, w, _ = rgb.shape
    raw = b"".join(b"\x00" + rgb[y].astype(np.uint8).tobytes() for y in range(h))
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    open(path, "wb").write(png)

def hexc(c):
    c = c.lstrip("#"); return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float)

# ---------------------------------------------------------------- the map
LAND = {  # name: polygon
    "A1": blob(290, 700, 62, 1, sx=1.45), "A2": blob(238, 468, 38, 2),
    "A3": blob(472, 414, 30, 3), "A4": blob(545, 598, 26, 4),
    "L": blob(1262, 250, 112, 5, rough=.32, sx=1.25), "E1": blob(1012, 136, 38, 6),
    "E2": blob(1440, 735, 56, 7), "E3": blob(640, 905, 30, 8),
}
STACKS = [blob(840 + dx, 760 + dy, r, 20 + i, rough=.4, n=24)
          for i, (dx, dy, r) in enumerate([(0, 0, 15), (34, -18, 11), (58, 14, 13), (20, 36, 9), (-30, 26, 10), (78, -20, 8)])]
REEF_OUT = blob(392, 560, 232, 9, rough=.18, sx=1.12, sy=.92)
REEF_IN = blob(398, 556, 168, 10, rough=.2, sx=1.08, sy=.88)
MAEL = (800, 330)

def inside(px, py, poly):
    poly = np.array(poly); x0, y0 = poly[:, 0], poly[:, 1]; x1, y1 = np.roll(x0, -1), np.roll(y0, -1)
    res = np.zeros(px.shape, bool)
    for i in range(len(poly)):
        cond = ((y0[i] > py) != (y1[i] > py)) & (px < (x1[i] - x0[i]) * (py - y0[i]) / (y1[i] - y0[i] + 1e-9) + x0[i])
        res ^= cond
    return res

def dist_to(px, py, polys):
    d = np.full(px.shape, 1e9)
    for poly in polys:
        p = np.array(poly); a = p; b = np.roll(p, -1, 0)
        for (ax, ay), (bx, by) in zip(a, b):
            vx, vy = bx - ax, by - ay
            t = np.clip(((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy + 1e-9), 0, 1)
            d = np.minimum(d, np.hypot(px - ax - t * vx, py - ay - t * vy))
    return d

# depth grid
STEP = 8
gx, gy = np.meshgrid(np.arange(0, W + STEP, STEP, dtype=float), np.arange(0, H + STEP, STEP, dtype=float))
solid = list(LAND.values()) + STACKS
dland = dist_to(gx, gy, solid)
land_mask = np.zeros(gx.shape, bool)
for p in solid: land_mask |= inside(gx, gy, p)
reef_mask = inside(gx, gy, REEF_OUT) & ~inside(gx, gy, REEF_IN)
lagoon = inside(gx, gy, REEF_IN)

def vnoise(x, y, scale, seed):
    g = np.random.default_rng(seed).uniform(0, 1, (64, 64))
    X, Y = x / scale, y / scale; xi, yi = np.floor(X).astype(int), np.floor(Y).astype(int); xf, yf = X - xi, Y - yi
    u, v = xf * xf * (3 - 2 * xf), yf * yf * (3 - 2 * yf)
    a = g[yi % 64, xi % 64]; b = g[yi % 64, (xi + 1) % 64]; c = g[(yi + 1) % 64, xi % 64]; d = g[(yi + 1) % 64, (xi + 1) % 64]
    return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v

def depth_at(x, y, dl, lag, reef):
    tx0, ty0, tx1, ty1 = 560, 1000, 1180, 0  # trench axis
    vx, vy = tx1 - tx0, ty1 - ty0
    t = ((x - tx0) * vx + (y - ty0) * vy) / (vx * vx + vy * vy)
    dtr = np.hypot(x - tx0 - t * vx, y - ty0 - t * vy)
    trench = np.exp(-(dtr / 80) ** 2)
    mael = np.exp(-(np.hypot(x - MAEL[0], y - MAEL[1]) / 90) ** 2)
    d = np.clip(dl / 210, 0, 1) * .62 + trench * .38 + mael * .3 + (vnoise(x, y, 130, 3) - .5) * .16
    d = np.where(lag, .12 + (vnoise(x, y, 60, 4)) * .05, d)
    d = np.where(reef, .04, d)
    return np.clip(d, 0, 1)

DEPTH = depth_at(gx, gy, dland, lagoon, reef_mask)
DEPTH[land_mask] = -0.1

def march(field, level):
    """marching squares -> joined polylines (world coords)"""
    segs = []
    F = field; ny, nx = F.shape
    for j in range(ny - 1):
        for i in range(nx - 1):
            v = [F[j, i], F[j, i + 1], F[j + 1, i + 1], F[j + 1, i]]
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            idx = sum(1 << k for k in range(4) if v[k] > level)
            if idx in (0, 15): continue
            e = []
            for k in range(4):
                a, b = k, (k + 1) % 4
                if (v[a] > level) != (v[b] > level):
                    t = (level - v[a]) / (v[b] - v[a])
                    e.append(((c[a][0] + (c[b][0] - c[a][0]) * t) * STEP, (c[a][1] + (c[b][1] - c[a][1]) * t) * STEP))
            if len(e) == 2: segs.append((e[0], e[1]))
            elif len(e) == 4: segs += [(e[0], e[1]), (e[2], e[3])]
    # join
    key = lambda p: (round(p[0], 1), round(p[1], 1))
    adj = {}
    for s in segs:
        for a, b in (s, s[::-1]): adj.setdefault(key(a), []).append(b)
    used = set(); lines = []
    for s in segs:
        k = (key(s[0]), key(s[1]))
        if k in used: continue
        used.add(k); used.add(k[::-1]); line = [s[0], s[1]]
        for end in (1, 0):
            while True:
                tip = line[-1] if end else line[0]
                nxt = None
                for q in adj.get(key(tip), []):
                    kk = (key(tip), key(q))
                    if kk not in used: nxt = q; used.add(kk); used.add(kk[::-1]); break
                if nxt is None: break
                if end: line.append(nxt)
                else: line.insert(0, nxt)
        if len(line) > 4: lines.append(chaikin(line[::2] if len(line) > 12 else line, 2))
    return lines

CONTOURS = {lv: march(DEPTH, lv) for lv in (0.15, 0.3, 0.45, 0.6, 0.75, 0.88)}

# ---------------------------------------------------------------- styles
STYLES = {
 "diorama": dict(  # painted miniature war-table, golden hour atoll
    water=["#7fd6c4", "#3aa6a3", "#1f7787", "#18566d", "#123f57", "#0d2c44"], lagoon="#8fe0cf", reef="#bfe8d2",
    land="#e3c58a", land2="#c9a565", veg="#4d8a3a", veg2="#7fb04c", rock="#8d8170", snow=None,
    ink="#1d2b2a", ow=1.4, contour="#e9f7ef", c_op=.32, shadow=(9, 7, "#08202a", .35), light=(-1, -1),
    coal="#8a98a2", coal2="#5f6d77", coalA="#f2c14e", tide="#1f4d4a", sail="#f3ead6", gold="#e0a93f",
    deep="#24452f", glow="#8ff5cf", fire="#ff9a3c", smoke="#5a5550", spark="#ffe08a", tracer="#fff1b8",
    splash="#f4fbff", fog="#f6f0e2", hatch=False, halftone=False, markers=False, rain=0.15, tint=("#ffb347", .10), vign=("#3a2410", .55),
    frost=False),
 "ink": dict(  # woodcut / heavy ink, storm-dark atoll
    water=["#4f7d74", "#3b625c", "#2b4a47", "#1f3735", "#162726", "#0e1a1a"], lagoon="#5e8c80", reef="#7ea392",
    land="#d8cdb2", land2="#a99c7e", veg="#25382e", veg2="#3f5a46", rock="#6d675c", snow=None,
    ink="#07090a", ow=3.0, contour="#c9c0a6", c_op=.22, shadow=(5, 5, "#000000", .55), light=(-1, -1),
    coal="#b8b2a2", coal2="#6f6a5f", coalA="#e8b64a", tide="#2c4744", sail="#e6dcc2", gold="#c89a3a",
    deep="#1b2a22", glow="#7ef0c0", fire="#ee6a2a", smoke="#1a1a1a", spark="#ffd27a", tracer="#ffe9b0",
    splash="#e9e2cf", fog="#cfc8b4", hatch=True, halftone=False, markers=False, rain=1.0, tint=("#0b1a1c", .25), vign=("#000000", .8),
    frost=False),
 "cic": dict(  # combat information center plot table, arctic night
    water=["#1d3b45", "#183139", "#132830", "#0f2128", "#0b1a20", "#081419"], lagoon="#2c5560", reef="#3e6f78",
    land="#c9d7d8", land2="#8fa5aa", veg="#4b6466", veg2="#6f8a8c", rock="#5e7274", snow="#e8f1f2",
    ink="#9ad2c8", ow=1.2, contour="#5fb0a6", c_op=.55, shadow=None, light=(-1, -1),
    coal="#e8c45a", coal2="#9c8236", coalA="#ffe28a", tide="#4fc6c0", sail="#bff2ee", gold="#4fc6c0",
    deep="#79e07a", glow="#b8ffb8", fire="#ff8a3c", smoke="#3a4a50", spark="#ffd27a", tracer="#ffe9b0",
    splash="#d8f4f4", fog="#a8c8cc", hatch=False, halftone=False, markers=True, rain=.6, tint=("#03110f", .0), vign=("#000000", .85),
    frost=True),
 "gouache": dict(  # flat painted fields + print grain, arctic golden hour
    water=["#7cc4c9", "#4f9fb0", "#367f99", "#2a6585", "#214e70", "#1a3b5a"], lagoon="#bfe3e4", reef="#d9efee",
    land="#f4efe4", land2="#b9cfe0", veg="#2f5b4f", veg2="#4f7f69", rock="#6b7f8f", snow="#fbf7ee",
    ink="#16314a", ow=0, contour="#ffe2a8", c_op=.35, shadow=(14, 9, "#102a44", .35), light=(1, -1),
    coal="#90a3ad", coal2="#5c6f7a", coalA="#ffc23d", tide="#1d5552", sail="#fff6e0", gold="#ffb43d",
    deep="#1d3b32", glow="#8ff5cf", fire="#ff8a2a", smoke="#6b6f78", spark="#fff0a8", tracer="#fff6c8",
    splash="#ffffff", fog="#fff3dc", hatch=False, halftone=True, markers=False, rain=0.0, tint=("#ffb347", .16), vign=("#0d2238", .45),
    frost=True),
}

# ---------------------------------------------------------------- water raster
def water_png(name, S):
    sc = 2 if name == "gouache" else 4
    xs, ys = np.meshgrid(np.arange(0, W, sc, dtype=float) + sc / 2, np.arange(0, H, sc, dtype=float) + sc / 2)
    dl = dist_to(xs, ys, solid)
    lag = inside(xs, ys, REEF_IN); rf = inside(xs, ys, REEF_OUT) & ~lag
    d = depth_at(xs, ys, dl, lag, rf)
    pal = np.array([hexc(c) for c in S["water"]])
    if name == "gouache":  # posterised bands
        t = np.floor(d * 6) / 5
    else:
        t = d
    t = np.clip(t, 0, 1) * (len(pal) - 1); i0 = np.floor(t).astype(int); i1 = np.minimum(i0 + 1, len(pal) - 1); fr = (t - i0)[..., None]
    rgb = pal[i0] * (1 - fr) + pal[i1] * fr
    rgb = np.where(lag[..., None], hexc(S["lagoon"]) * .6 + rgb * .4, rgb)
    rgb = np.where(rf[..., None], hexc(S["reef"]) * .4 + rgb * .6, rgb)
    # chop: directional streak noise
    chop = vnoise(xs * 1.0, ys * 3.2, 9, 11) - .5
    amt = {"diorama": 14, "ink": 18, "cic": 6, "gouache": 6}[name]
    rgb += chop[..., None] * amt
    # light: golden from a corner / storm darkening
    lx, ly = (0, 0) if name == "diorama" else (W, 0)
    glow = np.exp(-(np.hypot(xs - lx, ys - ly) / 900) ** 2)
    if name in ("diorama", "gouache"):
        rgb = rgb * (1 - .14 * glow[..., None]) + hexc("#ffd98a") * .14 * glow[..., None]
    if name == "ink":
        storm = np.clip((xs - 1100) / 500, 0, 1)
        rgb = rgb * (1 - .55 * storm[..., None])
    if name == "cic":  # lamp pool
        lamp = np.exp(-(np.hypot(xs - 820, ys - 520) / 650) ** 2)
        rgb = rgb * (.55 + .6 * lamp[..., None])
    write_png(os.path.join(OUT, f"{name}-water.png"), np.clip(rgb, 0, 255))

# ---------------------------------------------------------------- svg pieces
class Svg:
    def __init__(s): s.parts = []
    def add(s, x): s.parts.append(x)
    def out(s, defs=""):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
                f"<defs>{defs}</defs>" + "".join(s.parts) + "</svg>")

def ship_hull(L, B, bow=.28):
    return [(L / 2, 0), (L / 2 - L * bow, B / 2), (-L / 2, B / 2 * .85), (-L / 2 - 2, 0), (-L / 2, -B / 2 * .85), (L / 2 - L * bow, -B / 2)]

def wake(sv, x, y, ang, L, S, spread=.35, n=3):
    c = S["splash"]
    for k in (-1, 1):
        p = [(-L / 2, 0), (-L / 2 - L * .9, k * L * spread), (-L / 2 - L * 1.6, k * L * spread * 1.5)]
        sv.add(f'<path d="{pathd(rot(p, ang, x, y), False)}" fill="none" stroke="{c}" stroke-width="1.6" stroke-opacity=".45" stroke-dasharray="6 5"/>')
    sv.add(f'<path d="{pathd(rot([(-L/2,0),(-L*1.5,0)], ang, x, y), False)}" stroke="{c}" stroke-width="{max(2, L/18):.1f}" stroke-opacity=".35" stroke-linecap="round"/>')

def shadow_of(sv, poly, S):
    if not S["shadow"]: return
    dx, dy, col, op = S["shadow"]
    sv.add(f'<polygon points="{pts([(x+dx,y+dy) for x,y in poly])}" fill="{col}" fill-opacity="{op}"/>')

def outline(S): return f'stroke="{S["ink"]}" stroke-width="{S["ow"]}" stroke-linejoin="round"' if S["ow"] else 'stroke="none"'

def crew(sv, x, y, n, r, S, seed, col=None):
    g = np.random.default_rng(seed)
    col = col or ("#f7efd9" if not S["markers"] else S["ink"])
    for _ in range(n):
        a, rr = g.uniform(0, 6.28), g.uniform(0, r)
        sv.add(f'<circle cx="{f(x+math.cos(a)*rr)}" cy="{f(y+math.sin(a)*rr)}" r="1.5" fill="{col}"/>'
               f'<circle cx="{f(x+math.cos(a)*rr+.6)}" cy="{f(y+math.sin(a)*rr+1.2)}" r=".9" fill="#1b1b1b" fill-opacity=".5"/>')

def marker_ring(sv, x, y, r, col, ang):
    sv.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="none" stroke="{col}" stroke-width="1.4" stroke-dasharray="3 3"/>')
    hx, hy = x + math.cos(ang) * (r + 10), y + math.sin(ang) * (r + 10)
    sv.add(f'<line x1="{f(x+math.cos(ang)*r)}" y1="{f(y+math.sin(ang)*r)}" x2="{f(hx)}" y2="{f(hy)}" stroke="{col}" stroke-width="2"/>')

def destroyer(sv, x, y, ang, S, L=96, B=18):
    wake(sv, x, y, ang, L, S)
    hull = rot(ship_hull(L, B), ang, x, y); shadow_of(sv, hull, S)
    sv.add(f'<polygon points="{pts(hull)}" fill="{S["coal"]}" {outline(S)}/>')
    sv.add(f'<polygon points="{pts(rot([(L*.1,-B*.25),(L*.1,B*.25),(-L*.2,B*.3),(-L*.2,-B*.3)], ang, x, y))}" fill="{S["coal2"]}"/>')
    for tx in (L * .3, -L * .32):
        cx, cy = rot([(tx, 0)], ang, x, y)[0]
        sv.add(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(B*.28)}" fill="{S["coal2"]}" {outline(S)}/>')
        bx, by = rot([(tx + B * .7, 0)], ang, x, y)[0]
        sv.add(f'<line x1="{f(cx)}" y1="{f(cy)}" x2="{f(bx)}" y2="{f(by)}" stroke="{S["ink"] if S["ow"] else S["coal2"]}" stroke-width="2.4"/>')
    sv.add(f'<polygon points="{pts(rot([(L*.42,-2),(L*.48,0),(L*.42,2)], ang, x, y))}" fill="{S["coalA"]}"/>')
    if S["markers"]: marker_ring(sv, x, y, L * .62, S["coal"], ang)

def gunboat(sv, x, y, ang, S, L=22):
    wake(sv, x, y, ang, L, S, spread=.5)
    hull = rot([(L / 2, 0), (-L / 2, L * .28), (-L * .35, 0), (-L / 2, -L * .28)], ang, x, y); shadow_of(sv, hull, S)
    sv.add(f'<polygon points="{pts(hull)}" fill="{S["coalA"]}" {outline(S)}/>')

def carrier(sv, x, y, ang, S, L=210, B=50):
    wake(sv, x, y, ang, L, S, spread=.22)
    hull = rot([(L / 2, 0), (L * .38, B * .42), (-L / 2, B * .45), (-L / 2, -B * .45), (L * .38, -B * .42)], ang, x, y)
    shadow_of(sv, hull, S)
    sv.add(f'<polygon points="{pts(hull)}" fill="{S["coal2"]}" {outline(S)}/>')
    deck = rot([(L * .44, -B * .05), (L * .3, B * .5), (-L * .5, B * .5), (-L * .5, -B * .38), (L * .2, -B * .38)], ang, x, y)
    sv.add(f'<polygon points="{pts(deck)}" fill="{S["coal"]}"/>')
    a, b = rot([(L * .36, B * .08), (-L * .46, B * .08)], ang, x, y)
    sv.add(f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{S["coalA"]}" stroke-width="1.6" stroke-dasharray="9 7"/>')
    isl = rot([(L * .02, -B * .38), (-L * .18, -B * .38), (-L * .18, -B * .6), (L * .02, -B * .6)], ang, x, y)
    sv.add(f'<polygon points="{pts(isl)}" fill="{S["coal2"]}" {outline(S)}/>')
    for px in (-L * .3, -L * .38, L * .05):  # parked aircraft
        cx, cy = rot([(px, B * .3)], ang, x, y)[0]
        pl = rot([(7, 0), (-6, 0)], ang, cx, cy); wg = rot([(0, -7), (0, 7)], ang, cx, cy)
        for p in (pl, wg):
            sv.add(f'<line x1="{f(p[0][0])}" y1="{f(p[0][1])}" x2="{f(p[1][0])}" y2="{f(p[1][1])}" stroke="{S["ink"] if S["ow"] else "#2b3a44"}" stroke-width="2.4" stroke-linecap="round"/>')
    cx, cy = rot([(-L * .1, B * .15)], ang, x, y)[0]; crew(sv, cx, cy, 9, 28, S, 41)
    if S["markers"]: marker_ring(sv, x, y, L * .58, S["coal"], ang)

def tender(sv, x, y, ang, S):
    wake(sv, x, y, ang, 34, S)
    hull = rot(ship_hull(34, 14, .2), ang, x, y); shadow_of(sv, hull, S)
    sv.add(f'<polygon points="{pts(hull)}" fill="{S["coal"]}" {outline(S)}/>')
    for k in (-6, 2):
        c = rot([(k, -4), (k + 6, -4), (k + 6, 4), (k, 4)], ang, x, y)
        sv.add(f'<polygon points="{pts(c)}" fill="{S["coalA"]}" fill-opacity=".9"/>')

def sailship(sv, x, y, ang, S, L=84, B=24, firing=False):
    wake(sv, x, y, ang, L, S)
    p = [(L / 2, 0)] + [(L / 2 - L * t, B / 2 * math.sin(math.pi * min(1, t * 1.3)) + 0) for t in np.linspace(.08, 1, 8)] + \
        [(L / 2 - L * t, -B / 2 * math.sin(math.pi * min(1, t * 1.3))) for t in np.linspace(1, .08, 8)]
    hull = rot(p, ang, x, y); shadow_of(sv, hull, S)
    sv.add(f'<polygon points="{pts(hull)}" fill="{S["tide"]}" {outline(S)}/>')
    a, b = rot([(L * .45, 0), (-L * .45, 0)], ang, x, y)
    sv.add(f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{S["gold"]}" stroke-width="1.5"/>')
    for mx, sw in ((L * .22, 1), (-L * .12, 1.2)):  # curved sails seen from above
        sail = [(mx, -B * .9 * sw), (mx + L * .1, 0), (mx, B * .9 * sw), (mx - L * .05, 0)]
        sv.add(f'<path d="{pathd(chaikin(rot(sail, ang, x, y), 2, True))}" fill="{S["sail"]}" fill-opacity=".95" {outline(S)}/>')
    if S["markers"]: marker_ring(sv, x, y, L * .62, S["tide"], ang)

def city(sv, x, y, S, R=74):
    if S["shadow"]:
        dx, dy, c, op = S["shadow"]; sv.add(f'<circle cx="{x+dx}" cy="{y+dy}" r="{R}" fill="{c}" fill-opacity="{op}"/>')
    sv.add(f'<circle cx="{x}" cy="{y}" r="{R}" fill="{S["tide"]}" {outline(S)}/>')
    sv.add(f'<circle cx="{x}" cy="{y}" r="{R*.78}" fill="none" stroke="{S["gold"]}" stroke-width="2" stroke-dasharray="14 6"/>')
    for k in range(8):
        a = k / 8 * 6.283 + .2
        sv.add(f'<line x1="{f(x+math.cos(a)*R*.3)}" y1="{f(y+math.sin(a)*R*.3)}" x2="{f(x+math.cos(a)*R*.95)}" y2="{f(y+math.sin(a)*R*.95)}" stroke="{S["sail"]}" stroke-opacity=".5" stroke-width="1.4"/>')
        tx, ty = x + math.cos(a + .39) * R * .62, y + math.sin(a + .39) * R * .62
        sv.add(f'<rect x="{f(tx-5)}" y="{f(ty-5)}" width="10" height="10" fill="{S["sail"]}" {outline(S)} transform="rotate({f(math.degrees(a))} {f(tx)} {f(ty)})"/>')
    sv.add(f'<circle cx="{x}" cy="{y}" r="{R*.26}" fill="{S["gold"]}" {outline(S)}/>')
    sv.add(f'<circle cx="{x-R*.07}" cy="{y-R*.08}" r="{R*.1}" fill="#ffffff" fill-opacity=".35"/>')
    crew(sv, x + 10, y + 20, 10, R * .5, S, 77)
    for k in range(5):  # anchor chains
        a = k / 5 * 6.283 + .5
        sv.add(f'<line x1="{f(x+math.cos(a)*R)}" y1="{f(y+math.sin(a)*R)}" x2="{f(x+math.cos(a)*(R+22))}" y2="{f(y+math.sin(a)*(R+22))}" stroke="{S["ink"] if S["ow"] else S["tide"]}" stroke-width="1.2" stroke-dasharray="2 2"/>')
    if S["markers"]: marker_ring(sv, x, y, R + 12, S["tide"], math.pi)

def leviathan(sv, S):
    path = [(1080 - t * 260, 650 - 70 * math.sin(t * 3.2) - t * 40) for t in np.linspace(0, 1, 26)]
    for i, (px, py) in enumerate(path):  # tail first
        r = 7 + 19 * (i / len(path)) ** .8
        op = .35 + .65 * (i / len(path))
        if S["shadow"] and i > 10:
            dx, dy, c, o = S["shadow"]; sv.add(f'<circle cx="{f(px+dx*.6)}" cy="{f(py+dy*.6)}" r="{f(r)}" fill="{c}" fill-opacity="{o*.6}"/>')
        sv.add(f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(r)}" fill="{S["deep"]}" fill-opacity="{f(op)}" {outline(S) if i>12 else ""}/>')
        if i % 3 == 0 and i > 4:
            sv.add(f'<circle cx="{f(px+r*.3)}" cy="{f(py-r*.45)}" r="{f(2+r*.08)}" fill="{S["glow"]}" fill-opacity=".9"/>')
    hx, hy = path[-1]
    for k in range(3):  # ripples
        sv.add(f'<ellipse cx="{f(hx+30)}" cy="{f(hy+10)}" rx="{70+k*28}" ry="{40+k*18}" fill="none" stroke="{S["splash"]}" stroke-opacity="{.4-k*.11:.2f}" stroke-width="1.5"/>')
    for k, (ex, ey) in enumerate([(-16, -10), (-6, 12), (-24, 6)]):  # tentacles to destroyer
        tp = chaikin([(hx, hy), (hx + ex - 12, hy + ey - 6), (782 + ex * .4, 562 + ey * .6)], 3)
        sv.add(f'<path d="{pathd(tp, False)}" fill="none" stroke="{S["deep"]}" stroke-width="{6-k}" stroke-linecap="round"/>')
    sv.add(f'<circle cx="{f(hx-6)}" cy="{f(hy-8)}" r="4" fill="{S["glow"]}"/>')
    if S["markers"]: marker_ring(sv, hx + 40, hy, 50, S["deep"], math.pi)

def eel(sv, x, y, ang, S, seed):
    p = [(-i * 4.0, math.sin(i * .9 + seed) * 4) for i in range(10)]
    q = rot(p, ang, x, y)
    sv.add(f'<path d="{pathd(chaikin(q,2), False)}" fill="none" stroke="{S["ink"] if S["ow"] else S["deep"]}" stroke-width="{7+S["ow"]}" stroke-linecap="round"/>')
    sv.add(f'<path d="{pathd(chaikin(q,2), False)}" fill="none" stroke="{S["deep"]}" stroke-width="6" stroke-linecap="round"/>')
    sv.add(f'<circle cx="{f(q[0][0])}" cy="{f(q[0][1])}" r="2" fill="{S["glow"]}"/>')

def contact(sv, x, y, S, seed):
    g = np.random.default_rng(seed)
    for k in range(3):
        sv.add(f'<ellipse cx="{f(x+g.uniform(-6,6))}" cy="{f(y+g.uniform(-6,6))}" rx="{18+k*9}" ry="{12+k*6}" fill="none" stroke="{S["glow"]}" stroke-opacity="{.55-k*.15:.2f}" stroke-dasharray="2 5" stroke-width="1.5"/>')
    sv.add(f'<circle cx="{x}" cy="{y}" r="3" fill="{S["glow"]}" fill-opacity=".8"/>')

def tracer(sv, a, b, S, w=2.0):
    sv.add(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{S["fire"]}" stroke-opacity=".35" stroke-width="{w*2.6}" stroke-linecap="round"/>'
           f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{S["tracer"]}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="26 18"/>')

def sparks(sv, x, y, S, seed, n=9, r=16):
    g = np.random.default_rng(seed)
    for _ in range(n):
        a = g.uniform(0, 6.28); l = g.uniform(5, r)
        sv.add(f'<line x1="{f(x)}" y1="{f(y)}" x2="{f(x+math.cos(a)*l)}" y2="{f(y+math.sin(a)*l)}" stroke="{S["spark"]}" stroke-width="1.6" stroke-linecap="round"/>')
    sv.add(f'<circle cx="{x}" cy="{y}" r="5" fill="#fffbe6"/><circle cx="{x}" cy="{y}" r="11" fill="{S["fire"]}" fill-opacity=".35"/>')
    for _ in range(6):  # debris
        a = g.uniform(0, 6.28); l = g.uniform(14, 28)
        dx, dy = x + math.cos(a) * l, y + math.sin(a) * l
        sv.add(f'<rect x="{f(dx-1.8)}" y="{f(dy-1)}" width="3.6" height="2" fill="{S["ink"] if S["ow"] else "#2b2b2b"}" transform="rotate({int(g.uniform(0,180))} {f(dx)} {f(dy)})"/>')

def splash(sv, x, y, S, big=False):
    for k in range(2 if not big else 4):
        r = (8 + k * 7) * (2.2 if big else 1)
        sv.add(f'<circle cx="{x}" cy="{y}" r="{f(r)}" fill="none" stroke="{S["splash"]}" stroke-opacity="{.8-k*.18:.2f}" stroke-width="{2.2 if k==0 else 1.2}"/>')
    g = np.random.default_rng(x * 7 + y)
    for _ in range(10 if not big else 22):
        a = g.uniform(0, 6.28); l = g.uniform(2, 9) * (2 if big else 1)
        sv.add(f'<circle cx="{f(x+math.cos(a)*l)}" cy="{f(y+math.sin(a)*l)}" r="{f(g.uniform(1,2.6))}" fill="{S["splash"]}"/>')

def arc(sv, a, b, S, h=120):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - h
    sv.add(f'<path d="M{a[0]},{a[1]} Q{f(mx)},{f(my)} {b[0]},{b[1]}" fill="none" stroke="{S["tracer"]}" stroke-opacity=".75" stroke-width="1.6" stroke-dasharray="3 7"/>')

def smoke(sv, x, y, S, seed, n=14, dx=3.2, dy=-2.0):
    g = np.random.default_rng(seed)
    for i in range(n):
        r = 8 + i * 2.2
        sv.add(f'<circle cx="{f(x+i*dx*3+g.uniform(-4,4))}" cy="{f(y+i*dy*3+g.uniform(-4,4))}" r="{f(r)}" fill="{S["smoke"]}" fill-opacity="{max(.06, .45-i*.028):.2f}"/>')

def node(sv, x, y, col, S, vp=False, prog=None):
    r = 20 if vp else 15
    hexp = [(x + math.cos(k / 6 * 6.283 + .52) * r, y + math.sin(k / 6 * 6.283 + .52) * r) for k in range(6)]
    sv.add(f'<polygon points="{pts(hexp)}" fill="{S["ink"] if S["ow"] else "#0d1f2b"}" fill-opacity=".55" stroke="{col}" stroke-width="2.4"/>')
    sv.add(f'<circle cx="{x}" cy="{y}" r="{r*.38}" fill="{col}"/>')
    if vp: sv.add(f'<circle cx="{x}" cy="{y}" r="{r+9}" fill="none" stroke="{col}" stroke-width="1.2" stroke-dasharray="2 4"/>')
    if prog is not None:
        a1 = -math.pi / 2 + prog * 6.283; R = r + 6
        sv.add(f'<path d="M{x},{y-R} A{R},{R} 0 {1 if prog>.5 else 0} 1 {f(x+math.cos(a1)*R)},{f(y+math.sin(a1)*R)}" fill="none" stroke="{col}" stroke-width="3"/>')

def palm(sv, x, y, S, seed, s=1.0):
    g = np.random.default_rng(seed)
    bend = 6 if S["rain"] > .5 else 0
    for k in range(6):
        a = k / 6 * 6.283 + g.uniform(-.3, .3)
        tip = (x + math.cos(a) * 13 * s + bend, y + math.sin(a) * 13 * s + bend * .4)
        mid = (x + math.cos(a + .25) * 8 * s, y + math.sin(a + .25) * 8 * s)
        sv.add(f'<path d="M{x},{y} Q{f(mid[0])},{f(mid[1])} {f(tip[0])},{f(tip[1])}" fill="none" stroke="{S["veg"]}" stroke-width="{3.2*s:.1f}" stroke-linecap="round"/>')
        sv.add(f'<path d="M{x},{y} Q{f(mid[0])},{f(mid[1])} {f(tip[0])},{f(tip[1])}" fill="none" stroke="{S["veg2"]}" stroke-width="1" stroke-linecap="round"/>')
    sv.add(f'<circle cx="{x}" cy="{y}" r="{2.2*s:.1f}" fill="#6b4a2a"/>')

def pine(sv, x, y, S, seed=0, s=1.0):
    p = [(x, y - 10 * s), (x + 6 * s, y + 4 * s), (x - 6 * s, y + 4 * s)]
    sv.add(f'<polygon points="{pts(p)}" fill="{S["veg"]}" {outline(S) if S["ow"] else ""}/>')
    sv.add(f'<polygon points="{pts([(x,y-10*s),(x+3*s,y-3*s),(x-2*s,y-4*s)])}" fill="{S["snow"] or "#fff"}" fill-opacity=".85"/>')

# ---------------------------------------------------------------- compose
def scene(name):
    S = STYLES[name]; sv = Svg(); defs = ""
    frost = S["frost"]
    # depth contours
    for lv, lines in CONTOURS.items():
        w = 1.0 if lv not in (0.15,) else 1.6
        dash = ' stroke-dasharray="1 5"' if lv > .8 else ""
        if name == "ink": dash = ""
        for ln in lines:
            sv.add(f'<path d="{pathd(ln, False)}" fill="none" stroke="{S["contour"]}" stroke-opacity="{S["c_op"]}" stroke-width="{w}"{dash}/>')
    # cic grid
    if S["markers"]:
        for gx_ in range(0, W, 100):
            sv.add(f'<line x1="{gx_}" y1="0" x2="{gx_}" y2="{H}" stroke="{S["ink"]}" stroke-opacity=".12"/>')
        for gy_ in range(0, H, 100):
            sv.add(f'<line x1="0" y1="{gy_}" x2="{W}" y2="{gy_}" stroke="{S["ink"]}" stroke-opacity=".12"/>')
    # water chop marks
    g = np.random.default_rng(3)
    nmarks = {"diorama": 520, "ink": 900, "cic": 0, "gouache": 160}[name]
    for _ in range(nmarks):
        x, y = g.uniform(0, W), g.uniform(0, H)
        j, i = int(y / STEP), int(x / STEP)
        if DEPTH[j, i] < .05: continue
        l = g.uniform(5, 14)
        if name == "ink":
            sv.add(f'<path d="M{f(x)},{f(y)} q{f(l/2)},-3 {f(l)},0" fill="none" stroke="#000" stroke-opacity=".45" stroke-width="1.3"/>')
        else:
            sv.add(f'<path d="M{f(x)},{f(y)} q{f(l/2)},-2.5 {f(l)},0" fill="none" stroke="{S["splash"]}" stroke-opacity=".22" stroke-width="1.1"/>')
    # ice floes (arctic)
    if frost:
        for _ in range(70):
            x, y = g.uniform(0, W), g.uniform(0, H)
            j, i = int(y / STEP), int(x / STEP)
            if DEPTH[j, i] < .08 or DEPTH[j, i] > .62 or math.hypot(x - 820, y - 600) < 160: continue
            fl = blob(x, y, g.uniform(5, 16), int(x * y) % 999, rough=.6, n=7)
            sv.add(f'<polygon points="{pts(fl)}" fill="{S["snow"]}" fill-opacity="{.9 if name=="gouache" else .55}" stroke="{S["ink"] if name=="cic" else "none"}" stroke-width=".8"/>')
    # maelstrom
    mx, my = MAEL
    for arm in range(4):
        sp = [(mx + math.cos(t + arm * 1.57) * (8 + t * 13), my + math.sin(t + arm * 1.57) * (8 + t * 13) * .85) for t in np.linspace(0, 6.4, 60)]
        sv.add(f'<path d="{pathd(sp, False)}" fill="none" stroke="{S["splash"] if name!="cic" else S["ink"]}" stroke-opacity="{.45 if name!="ink" else .35}" stroke-width="{2.2 if name!="cic" else 1.2}" stroke-linecap="round"/>')
    sv.add(f'<circle cx="{mx}" cy="{my}" r="14" fill="#000" fill-opacity=".55"/>')
    # land
    sv.add(f'<path d="{pathd(REEF_OUT)} {pathd(REEF_IN)}" fill-rule="evenodd" fill="{S["reef"]}" fill-opacity="{.12 if not frost else .35}" stroke="{S["splash"]}" stroke-opacity=".5" stroke-dasharray="4 4"/>')
    def island(poly, rocky=False):
        if S["shadow"]: shadow_of(sv, poly, S)
        if name != "cic":  # beach / shallows ring
            sv.add(f'<polygon points="{pts(poly)}" fill="none" stroke="{S["splash"]}" stroke-opacity=".55" stroke-width="7"/>')
        top = S["snow"] if frost else (S["rock"] if rocky else S["land"])
        sv.add(f'<polygon points="{pts(poly)}" fill="{S["land2"] if not frost else S["land2"]}" {outline(S)}/>')
        cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
        lx, ly = S["light"]
        inner = [(cx + (x - cx) * .86 + lx * 3, cy + (y - cy) * .86 + ly * 3) for x, y in poly]
        sv.add(f'<polygon points="{pts(inner)}" fill="{top}"/>')
        if not frost and not rocky:
            vegp = [(cx + (x - cx) * .55 + lx * 4, cy + (y - cy) * .55 + ly * 4) for x, y in poly]
            sv.add(f'<path d="{pathd(chaikin(vegp, 2, True))}" fill="{S["veg"]}" fill-opacity=".9"/>')
        if S["hatch"]:  # crosshatch the shadow side
            for k in range(-140, 140, 6):
                sv.add(f'<line x1="{f(cx+k)}" y1="{f(cy-120)}" x2="{f(cx+k+120)}" y2="{f(cy)}" stroke="#000" stroke-opacity=".0"/>')
        return cx, cy
    for k, poly in LAND.items():
        island(poly, rocky=(k == "L"))
    for st in STACKS: island(st, rocky=True)
    if S["hatch"]:  # crosshatch shadow sides of all land, clipped
        clip = "".join(f'<polygon points="{pts([(x+5,y+5) for x,y in p])}"/>' for p in solid)
        defs += f'<clipPath id="lc">{clip}</clipPath>'
        lines = "".join(f'<line x1="{x}" y1="0" x2="{x+400}" y2="400" />' for x in range(-400, W, 7))
        sv.add(f'<g clip-path="url(#lc)" stroke="#000" stroke-opacity=".5" stroke-width="1.2">{lines}</g>')
    # trees + coalition shipyard + lighthouse
    tg = np.random.default_rng(12)
    for key, n in (("A1", 6), ("A2", 5), ("A3", 4), ("A4", 2), ("E1", 3), ("E2", 5), ("L", 4)):
        poly = LAND[key]; cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
        for _ in range(n):
            a, r = tg.uniform(0, 6.28), tg.uniform(0, 26 if key != "L" else 60)
            tx, ty = cx + math.cos(a) * r * (1.3 if key == "A1" else 1), cy + math.sin(a) * r * .7
            if key == "A1" and tx > 300: continue
            (pine if frost else palm)(sv, tx, ty, S, int(tx * 3 + ty), 1.35)
    # shipyard on A1 east shore
    for k in range(3):
        y0 = 682 + k * 18
        sv.add(f'<rect x="352" y="{y0}" width="46" height="5" fill="{S["coal2"]}" {outline(S)}/>')
    sv.add(f'<rect x="318" y="672" width="34" height="58" fill="{S["coal"]}" {outline(S)}/>')
    sv.add(f'<path d="M322,680 h26 M322,690 h26 M322,700 h26" stroke="{S["coalA"]}" stroke-width="2" stroke-dasharray="4 3"/>')
    sv.add(f'<path d="M368,676 v-22 h30" fill="none" stroke="{S["coalA"]}" stroke-width="3" stroke-linejoin="round"/>')
    crew(sv, 300, 700, 12, 22, S, 9)
    # harbour wall on L (south side) with moored tide boats
    hw = chaikin([(1150, 330), (1210, 372), (1290, 382), (1350, 352)], 3)
    sv.add(f'<path d="{pathd(hw, False)}" fill="none" stroke="{S["ink"] if S["ow"] else S["rock"]}" stroke-width="10" stroke-linecap="round"/>'
           f'<path d="{pathd(hw, False)}" fill="none" stroke="{S["land2"]}" stroke-width="6" stroke-linecap="round"/>')
    for bx in (1205, 1240, 1275):
        hull = rot(ship_hull(26, 9), 1.45, bx, 350)
        sv.add(f'<polygon points="{pts(hull)}" fill="{S["tide"]}" {outline(S)}/>')
    # lighthouse + beam
    lx, ly = 1225, 205
    beam = [(lx, ly), (lx - 420, ly + 120), (lx - 380, ly + 260)]
    sv.add(f'<polygon points="{pts(beam)}" fill="{"#fff4cc" if name!="cic" else S["tide"]}" fill-opacity="{.13 if name!="gouache" else .2}"/>')
    sv.add(f'<circle cx="{lx}" cy="{ly}" r="11" fill="{S["sail"]}" {outline(S)}/><circle cx="{lx}" cy="{ly}" r="5" fill="{S["gold"]}"/>')
    crew(sv, 1270, 235, 7, 22, S, 31)
    # Deep reef-nest at stacks
    for k, (dx, dy) in enumerate([(10, 12), (40, 0), (64, 30), (-8, 40), (30, 44)]):
        sv.add(f'<circle cx="{850+dx}" cy="{770+dy}" r="{6+k%3*3}" fill="{S["deep"]}" fill-opacity=".85"/>'
               f'<circle cx="{850+dx}" cy="{770+dy}" r="2" fill="{S["glow"]}"/>')
    # nodes
    node(sv, 560, 640, S["coalA"], S)                 # coalition, A4
    node(sv, 640, 860, S["coalA"], S)                 # coalition, E3
    node(sv, 1290, 205, S["gold"], S, vp=True)        # tide, lighthouse VP
    node(sv, 880, 820, S["glow"], S, vp=True, prog=.62)  # contested VP at stacks (deep capturing)
    node(sv, 1012, 92, "#d9dfe2", S)                   # neutral E1
    node(sv, 850, 410, "#d9dfe2", S, vp=True)          # neutral VP, maelstrom rim
    # supply route (painted)
    route = chaikin([(400, 712), (430, 800), (520, 860), (610, 810), (650, 790)], 3)
    sv.add(f'<path d="{pathd(route, False)}" fill="none" stroke="{S["coalA"]}" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/>')
    tender(sv, 512, 856, -.2, S)
    # units
    carrier(sv, 690, 770, -.38, S)
    destroyer(sv, 790, 560, -.62, S)
    destroyer(sv, 700, 660, -.5, S)
    for gx_, gy_ in ((598, 452), (618, 476), (576, 478), (600, 500)):
        gunboat(sv, gx_, gy_, -.7, S)
    leviathan(sv, S)
    for k, (ex, ey) in enumerate([(880, 700), (905, 722), (868, 730), (900, 690)]):
        eel(sv, ex, ey, 3.5, S, k)
    contact(sv, 1010, 420, S, 1); contact(sv, 1090, 300, S, 2)
    sailship(sv, 1135, 430, 3.4, S)
    sailship(sv, 1180, 540, 3.25, S)
    city(sv, 1345, 560, S)
    # torpedo wakes from coalition sub contact toward sail ship
    contact(sv, 1150, 720, S, 3)
    for k in (-1, 1):
        sv.add(f'<line x1="1150" y1="710" x2="{1172+k*10}" y2="{600}" stroke="{S["splash"]}" stroke-width="2" stroke-dasharray="1 4" stroke-linecap="round"/>')
    # wreck (temporary cover) burning
    wr = rot(ship_hull(70, 16), .9, 990, 830)
    sv.add(f'<polygon points="{pts(wr)}" fill="{S["coal2"]}" fill-opacity=".8" {outline(S)} transform="rotate(8 990 830)"/>')
    for fx, fy in ((985, 822), (1000, 838)):
        sv.add(f'<circle cx="{fx}" cy="{fy}" r="7" fill="{S["fire"]}"/><circle cx="{fx}" cy="{fy}" r="3" fill="#fff2c0"/>')
    smoke(sv, 995, 815, S, 5)
    smoke(sv, 798, 548, S, 6, n=9)
    # combat FX
    tracer(sv, (712, 650), (872, 708), S); tracer(sv, (690, 668), (880, 728), S, 1.6)
    sparks(sv, 878, 712, S, 1)
    tracer(sv, (612, 470), (760, 540), S, 1.2)
    arc(sv, (1120, 432), (800, 552), S, 150); arc(sv, (1165, 538), (720, 604), S, 170)
    sparks(sv, 800, 552, S, 2, n=12, r=20)
    splash(sv, 742, 612, S); splash(sv, 830, 610, S); splash(sv, 760, 500, S)
    splash(sv, 640, 700, S, big=True)  # the city's big gun: rings only for big weapons
    arc(sv, (1320, 540), (640, 700), S, 260)
    # conjured fog bank
    fg = np.random.default_rng(4)
    defs += '<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter>'
    fog = "".join(f'<circle cx="{f(fg.uniform(1010,1110))}" cy="{f(fg.uniform(360,640))}" r="{f(fg.uniform(24,52))}"/>' for _ in range(18))
    sv.add(f'<g filter="url(#soft)" fill="{S["fog"]}" fill-opacity="{.42 if name!="cic" else .25}">{fog}</g>')
    # storm wall (east edge)
    if S["rain"] > 0:
        rg = np.random.default_rng(8)
        dark = {"ink": .55, "cic": .35, "diorama": .18, "gouache": 0}[name]
        sv.add(f'<polygon points="1420,0 1600,0 1600,1000 1330,1000" fill="#05090c" fill-opacity="{dark}" filter="url(#soft)"/>')
        streaks = "".join(f'<line x1="{f(x)}" y1="{f(y)}" x2="{f(x-9)}" y2="{f(y+26)}"/>' for x, y in zip(rg.uniform(1360, 1600, int(500*S["rain"])), rg.uniform(0, 1000, int(500*S["rain"]))))
        sv.add(f'<g stroke="{S["splash"]}" stroke-opacity=".35" stroke-width="1">{streaks}</g>')
    # rain over everything in the storm-dark styles
    if name in ("ink",):
        rg = np.random.default_rng(9)
        streaks = "".join(f'<line x1="{f(x)}" y1="{f(y)}" x2="{f(x-5)}" y2="{f(y+16)}"/>' for x, y in zip(rg.uniform(0, W, 420), rg.uniform(0, H, 420)))
        sv.add(f'<g stroke="#e9e2cf" stroke-opacity=".18" stroke-width="1">{streaks}</g>')
        sv.add('<path d="M1500,0 L1470,90 L1492,96 L1440,230 L1462,236 L1405,370" fill="none" stroke="#fff6d8" stroke-width="2.4" stroke-opacity=".8"/>')
    if S["halftone"]:  # print grain: dot screen on the shaded half
        defs += ('<pattern id="ht" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">'
                 '<circle cx="3.5" cy="3.5" r="1.4" fill="#0d2238" fill-opacity=".22"/></pattern>')
        sv.add(f'<polygon points="0,380 1600,1000 0,1000" fill="url(#ht)"/>')
    if S["markers"]:  # radar sweep wedge + scope rings + grease pencil
        cx, cy = 820, 520
        for r in (200, 400, 600):
            sv.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#7cffb2" stroke-opacity=".12" stroke-dasharray="2 6"/>')
        sv.add(f'<path d="M{cx},{cy} L{cx+700},{cy-260} A746,746 0 0 1 {cx+735},{cy-30} Z" fill="#7cffb2" fill-opacity=".07"/>')
        sv.add(f'<line x1="{cx}" y1="{cy}" x2="{cx+735}" y2="{cy-30}" stroke="#7cffb2" stroke-opacity=".45" stroke-width="1.5"/>')
        gp = "#ff9a3c"
        sv.add(f'<path d="M740,700 C800,760 900,780 980,760" fill="none" stroke="{gp}" stroke-width="4" stroke-linecap="round" stroke-opacity=".85"/>'
               f'<path d="M965,745 L982,760 L962,772" fill="none" stroke="{gp}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" stroke-opacity=".85"/>'
               f'<ellipse cx="1060" cy="470" rx="90" ry="140" fill="none" stroke="{gp}" stroke-width="3" stroke-opacity=".7" transform="rotate(-12 1060 470)"/>'
               f'<path d="M1030,250 l40,40 M1070,250 l-40,40" stroke="{gp}" stroke-width="4" stroke-linecap="round" stroke-opacity=".8"/>')
    # golden tint + vignette (as gradients)
    tc, top = S["tint"]
    if top:
        defs += f'<linearGradient id="tint" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{tc}" stop-opacity="{top}"/><stop offset=".7" stop-color="{tc}" stop-opacity="0"/></linearGradient>'
        sv.add(f'<rect width="{W}" height="{H}" fill="url(#tint)"/>')
    vc, vo = S["vign"]
    defs += f'<radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="{vc}" stop-opacity="0"/><stop offset="1" stop-color="{vc}" stop-opacity="{vo}"/></radialGradient>'
    sv.add(f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
    open(os.path.join(OUT, f"{name}-scene.svg"), "w").write(sv.out(defs))

if __name__ == "__main__":
    for n in STYLES:
        water_png(n, STYLES[n]); scene(n)
    for fn in sorted(os.listdir(OUT)):
        print(fn, os.path.getsize(os.path.join(OUT, fn)) // 1024, "KB")
