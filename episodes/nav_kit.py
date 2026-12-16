import math, random
from stage import C, K, set_interp
import ep_tools as T
from props.lib import M, glyph, spawn

PAPER = (1.0, 0.98, 0.94)
BLUE, ORANGE, GREEN, RED = (0.04, 0.14, 0.55), (0.7, 0.2, 0.02), (0.05, 0.42, 0.15), (0.62, 0.06, 0.08)


def label(txt, rgb, loc, w, f_in, f_out, h=0.27, sz=0.2, parent=None):
    e = C.empty('lab', parent, loc)
    C.rounded_box('card', (0, 0, 0), (w, 0.03, h), 0.5, M(PAPER, rough=0.5, coat=0.3, emit=0.15), e)
    glyph(txt, sz, 0.012, M(rgb, rough=0.35, coat=0.5, emit=0.15), e, (0, -0.022, -0.004))
    T.pop_in(e, f_in, 1.0, 8)
    T.pop_out(e, f_out, 1.0, 6)
    return e


def show(o, f_in, f_out=None, s=1.0):
    K(o, 'scale', 0, (0, 0, 0))
    T.pop_in(o, f_in, s, 8)
    if f_out:
        T.pop_out(o, f_out, s, 6)
    return o


def abeto(loc, seed=2212, n=26, lit_from=None, parent=None):
    rnd = random.Random(seed)
    green = M((0.08, 0.36, 0.2), rough=0.7, coat=0.2)
    trunk = M((0.42, 0.26, 0.16), rough=0.7)
    tree = C.empty('abeto', parent, loc)
    C.tube('trunk', [(0, 0, 0), (0, 0, 0.3)], 0.07, trunk, tree)
    for k, (z, r, h) in enumerate(((0.22, 0.5, 0.7), (0.62, 0.4, 0.6), (0.98, 0.29, 0.52))):
        tier = C.empty(f'tier{k}', tree, (0, 0, z))
        C.lathe('c', [(0.0, 0.0), (0.0, r), (h, 0.0)], green, tier, segs=48)
    C.sphere('top', (0, 0, 1.52), (0.06, 0.06, 0.06), M((1.0, 0.82, 0.3), rough=0.3, emit=0.6), tree, 16)
    cols = [(1.0, 0.3, 0.25), (1.0, 0.85, 0.25), (0.35, 0.65, 1.0), (1.0, 0.55, 0.85)]
    for k in range(n):
        u = rnd.random()
        z = 0.28 + u * 1.12
        rad = (0.48 - 0.36 * u) * 0.98
        a = rnd.uniform(-2.6, -0.5)
        col = cols[k % 4]
        b = C.sphere('bulb', (rad * math.cos(a), rad * math.sin(a), z), (0.034, 0.034, 0.034), M(col, rough=0.3, emit=1.2), tree, 12)
        if lit_from is not None:
            s = b.scale.copy()
            K(b, 'scale', 0, (0, 0, 0))
            K(b, 'scale', lit_from + k, (0, 0, 0))
            K(b, 'scale', lit_from + k + 1, tuple(s))
            set_interp(b, 'CONSTANT')
    return tree


def gift(loc, body=(0.75, 0.12, 0.14), ribbon=(1.0, 0.85, 0.3), size=(0.5, 0.42, 0.36), parent=None):
    W, D, H = size
    g = C.empty('gift', parent, loc)
    bm = M(body, rough=0.4, coat=0.6)
    rm = M(ribbon, rough=0.3, coat=0.7, emit=0.1)
    C.rounded_box('box', (0, 0, H / 2), (W, D, H), 0.03, bm, g)
    C.rounded_box('rx', (0, 0, H / 2), (0.07, D + 0.01, H + 0.01), 0.01, rm, g)
    C.rounded_box('ry', (0, 0, H / 2), (W + 0.01, 0.07, H + 0.01), 0.01, rm, g)
    lid = C.empty('lid', g, (0, 0, H))
    C.rounded_box('l', (0, 0, 0.04), (W + 0.05, D + 0.05, 0.08), 0.02, bm, lid)
    C.rounded_box('lx', (0, 0, 0.04), (0.075, D + 0.06, 0.09), 0.01, rm, lid)
    C.rounded_box('ly', (0, 0, 0.04), (W + 0.06, 0.075, 0.09), 0.01, rm, lid)
    for sx in (-1, 1):
        C.sphere('bow', (sx * 0.07, 0, 0.12), (0.08, 0.035, 0.05), rm, lid, 16, rot=(0, math.radians(sx * 25), 0))
    return g, lid


def calendar(loc, day, month='DIC', scale=2.2, seed=24, parent=None):
    return spawn('date_card', 0, seed, 'pastel', loc, scale, 0, parent, label=(day, month))


def ring(loc, f, rgb=RED, r=0.3, parent=None):
    g = C.empty('ring', parent, loc)
    C.lathe('r', [(0.0, r), (0.025, r + 0.03), (0.0, r + 0.06)], M(rgb, rough=0.3, emit=0.4), g, segs=40)
    g.rotation_euler = (math.radians(90), 0, 0)
    return show(g, f)


GOLD = (1.0, 0.78, 0.22)
GEMS = [(0.85, 0.12, 0.18), (0.15, 0.45, 0.85), (0.1, 0.6, 0.3)]


def crown(loc, k=0, parent=None):
    gm = M(GOLD, rough=0.25, coat=0.8, emit=0.2)
    cr = C.empty('corona', parent, loc)
    C.lathe('c', [(0.0, 0.1), (0.1, 0.1), (0.1, 0.092), (0.01, 0.092)], gm, cr, segs=40)
    for j in range(5):
        a = 2 * math.pi * j / 5
        C.sphere('p', (0.1 * math.cos(a), 0.1 * math.sin(a), 0.13), (0.022, 0.022, 0.04), gm, cr, 10)
    C.sphere('gem', (0, -0.1, 0.05), (0.025, 0.012, 0.025), M(GEMS[k % 3], rough=0.2, coat=0.9, emit=0.3), cr, 12)
    cr.rotation_euler = (math.radians(12), 0, 0)
    return cr


def roscon(loc, R=0.3, seed=601, parent=None):
    rnd = random.Random(seed)
    g = C.empty('roscon', parent, loc)
    t = 0.11
    prof = [(0.0, R - t), (0.05, R - t - 0.02), (0.11, R - t + 0.02), (0.14, R), (0.11, R + t - 0.02), (0.05, R + t + 0.02), (0.0, R + t)]
    C.lathe('dough', prof, M((0.82, 0.52, 0.22), rough=0.55, coat=0.35), g, segs=64)
    sugar = M((1.0, 0.98, 0.94), rough=0.6, emit=0.1)
    cols = [(0.9, 0.12, 0.15), (0.1, 0.55, 0.2), (1.0, 0.55, 0.08), (0.95, 0.8, 0.15)]
    n = 12
    for k in range(n):
        a = 2 * math.pi * (k + 0.5 * rnd.random()) / n
        rr = R + rnd.uniform(-0.03, 0.03)
        C.rounded_box('fruit', (rr * math.cos(a), rr * math.sin(a), 0.145), (0.07, 0.05, 0.03), 0.012, M(cols[k % 4], rough=0.2, coat=0.9, emit=0.15), g)
    for k in range(26):
        a = rnd.uniform(0, 2 * math.pi)
        rr = R + rnd.uniform(-0.07, 0.07)
        C.sphere('sug', (rr * math.cos(a), rr * math.sin(a), 0.14), (0.012, 0.012, 0.008), sugar, g, 8)
    return g


def window(loc, w=1.0, h=1.1, parent=None):
    wood = M((0.95, 0.93, 0.88), rough=0.5, coat=0.3)
    glass = M((0.12, 0.2, 0.48), rough=0.15, coat=0.9, emit=0.35)
    star = M((1.0, 0.92, 0.6), rough=0.3, emit=2.4)
    g = C.empty('ventana', parent, loc)
    C.rounded_box('glass', (0, 0.02, 0), (w, 0.02, h), 0.01, glass, g)
    for x in (-w / 2, 0, w / 2):
        C.rounded_box('v', (x, 0, 0), (0.07, 0.06, h + 0.07), 0.015, wood, g)
    for z in (-h / 2, 0, h / 2):
        C.rounded_box('h', (0, 0, z), (w + 0.07, 0.06, 0.07), 0.015, wood, g)
    C.rounded_box('sill', (0, -0.08, -h / 2 - 0.05), (w + 0.2, 0.2, 0.05), 0.015, wood, g)
    for x, z in ((-0.3, 0.32), (0.22, 0.4), (0.33, -0.2), (-0.18, -0.28), (0.12, 0.1)):
        C.sphere('st', (x * w, 0.0, z * h), (0.03, 0.01, 0.03), star, g, 10)
    return g
