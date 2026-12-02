from stage import *
from stage import sky_m, sun, w
from episodes.nav26_04_plan import *
import random
import ep_tools as T
from props.lib import spawn, auto_dress, M, MA, glyph
from props.costumes import dress
from episodes.nav_look import winter
EID = 'nav26_04'
Z0 = 0.08
auto_dress(EID, ENV)
winter()
F = {l[0]: l[3] for l in LINES}
D = {l[0]: int(T.dur(f'ep_{EID}_{l[0]}', l[2]) * FPS) for l in LINES}
rnd = random.Random(2212)

DUSK = 34
ramp = sky_m.node_tree.nodes['Color Ramp'].color_ramp
bg = w.node_tree.nodes['Background'].inputs[0]
for f, c0, c1, e, sc, b in ((0, (0.9, 0.95, 1.0, 1), (0.5, 0.68, 0.95, 1), 2.2, (0.95, 0.97, 1.0), (0.6, 0.7, 0.88, 1)),
                            (DUSK, (0.5, 0.45, 0.78, 1), (0.1, 0.12, 0.34, 1), 1.3, (0.75, 0.8, 1.0), (0.32, 0.36, 0.62, 1))):
    ramp.elements[0].color = c0
    ramp.elements[1].color = c1
    ramp.elements[0].keyframe_insert('color', frame=f)
    ramp.elements[1].keyframe_insert('color', frame=f)
    sun.data.energy = e
    sun.data.color = sc
    sun.data.keyframe_insert('energy', frame=f)
    sun.data.keyframe_insert('color', frame=f)
    bg.default_value = b
    bg.keyframe_insert('default_value', frame=f)

SUNM = M((1.0, 0.62, 0.2), rough=0.3, emit=2.5)
setsun = C.empty('setsun', None, (1.8, 3.2, 1.5))
C.sphere('s', (0, 0, 0), (0.38, 0.38, 0.38), SUNM, setsun, 32)
K(setsun, 'location', 0, (1.8, 3.2, 1.1))
K(setsun, 'location', DUSK, (1.8, 3.2, -0.45))
K(setsun, 'scale', DUSK, (1, 1, 1))
K(setsun, 'scale', DUSK + 1, (0, 0, 0))
HILL = M((0.86, 0.9, 0.98), rough=0.8)
C.sphere('hill', (1.6, 2.9, -0.2), (1.6, 0.5, 0.55), HILL, None, 40)

GREEN = M((0.08, 0.36, 0.2), rough=0.7, coat=0.2)
TRUNK = M((0.42, 0.26, 0.16), rough=0.7)
AX, AY = 0.82, -0.05
tree = C.empty('abeto', None, (AX, AY, Z0))
C.tube('trunk', [(0, 0, 0), (0, 0, 0.3)], 0.07, TRUNK, tree)
for k, (z, r, h) in enumerate(((0.22, 0.5, 0.7), (0.62, 0.4, 0.6), (0.98, 0.29, 0.52))):
    tier = C.empty(f'tier{k}', tree, (0, 0, z))
    C.lathe('c', [(0.0, 0.0), (0.0, r), (h, 0.0)], GREEN, tier, segs=48)
C.sphere('top', (0, 0, 1.52), (0.06, 0.06, 0.06), M((1.0, 0.82, 0.3), rough=0.3, emit=0.4), tree, 16)
LIGHTS = [(1.0, 0.3, 0.25), (1.0, 0.85, 0.25), (0.35, 0.65, 1.0), (1.0, 0.55, 0.85)]
BULBS = []
for k in range(26):
    u = rnd.random()
    z = 0.28 + u * 1.12
    rad = (0.48 - 0.36 * u) * 0.98
    a = rnd.uniform(-2.6, -0.5)
    col = LIGHTS[k % 4]
    off = M(tuple(c * 0.45 for c in col), rough=0.3)
    on = M(col, rough=0.3, emit=1.2)
    b = C.sphere('bulb', (rad * math.cos(a), rad * math.sin(a), z), (0.03, 0.03, 0.03), off, tree, 12)
    b2 = C.sphere('glow', (rad * math.cos(a), rad * math.sin(a), z), (0.034, 0.034, 0.034), on, tree, 12)
    BULBS.append(b2)
LON = F['m3'] + 18
for k, b in enumerate(BULBS):
    s = b.scale.copy()
    K(b, 'scale', 0, (0, 0, 0))
    K(b, 'scale', LON + k, (0, 0, 0))
    K(b, 'scale', LON + k + 1, tuple(s))
    set_interp(b, 'CONSTANT')

BX, BY, BZ = -0.3, 0.55, 1.55
BOARD = M((0.06, 0.1, 0.28), rough=0.7, coat=0.2)
board = C.empty('board', None, (BX, BY, BZ))
C.rounded_box('b', (0, 0, 0), (1.75, 0.08, 1.3), 0.06, BOARD, board)
C.tube('legL', [(-0.7, 0.02, -0.6), (-0.7, 0.02, -BZ + Z0)], 0.035, TRUNK, board)
C.tube('legR', [(0.7, 0.02, -0.6), (0.7, 0.02, -BZ + Z0)], 0.035, TRUNK, board)
FY = -0.05
GZ = -0.42
C.rounded_box('ground', (0, FY, GZ - 0.04), (1.55, 0.02, 0.05), 0.01, M((0.85, 0.92, 1.0), rough=0.5, emit=0.3), board)


def arc(R, Hh, col, f0, f1, n=22, name='arc'):
    g = C.empty(name, board, (0, 0, 0))
    m = M(col, rough=0.3, emit=0.9)
    sm = C.empty('sun', g, (-R, FY - 0.02, GZ))
    C.sphere('s', (0, 0, 0), (0.075, 0.03, 0.075), M((1.0, 0.85, 0.25), rough=0.3, emit=2.0), sm, 24)
    K(sm, 'scale', 0, (0, 0, 0))
    T.pop_in(sm, f0, 1.0, 6)
    for k in range(n + 1):
        t = math.pi * (1 - k / n)
        p = (R * math.cos(t), FY - 0.01, GZ + Hh * math.sin(t))
        f = f0 + 6 + int((f1 - f0 - 6) * k / n)
        K(sm, 'location', f, p)
        d = C.sphere('d', p, (0.022, 0.01, 0.022), m, g, 10)
        K(d, 'scale', 0, (0, 0, 0))
        K(d, 'scale', f, (0, 0, 0))
        K(d, 'scale', f + 2, (0.022, 0.01, 0.022))
    T.pop_out(sm, f1 + 6, 1.0, 6)
    return g


SUMMER = (1.0, 0.6, 0.2)
WINTER = (0.5, 0.78, 1.0)
arc(0.72, 0.88, SUMMER, F['m2'] + 4, F['m2'] + D['m2'] + 6, 26, 'summer')
arc(0.32, 0.34, WINTER, F['b2'] + 4, F['b2'] + D['b2'] + 4, 14, 'winter')
G0 = F['m4'] + 14
arc(0.38, 0.4, (1.0, 0.92, 0.5), G0, G0 + 30, 14, 'more1')
arc(0.44, 0.46, (1.0, 0.92, 0.5), G0 + 38, G0 + 68, 14, 'more2')


def label(txt, rgb, loc, w, f_in, f_out, h=0.27, sz=0.2):
    e = C.empty('lab', None, loc)
    C.rounded_box('card', (0, 0, 0), (w, 0.03, h), 0.5, M((1.0, 0.98, 0.94), rough=0.5, coat=0.3, emit=0.15), e)
    glyph(txt, sz, 0.012, M(rgb, rough=0.35, coat=0.5, emit=0.15), e, (0, -0.022, -0.004))
    T.pop_in(e, f_in, 1.0, 8)
    T.pop_out(e, f_out, 1.0, 6)
    return e


BC, OC, GC = (0.04, 0.14, 0.55), (0.7, 0.2, 0.02), (0.05, 0.42, 0.15)
label('INVIERNO', BC, (0.0, -1.7, 2.05), 0.95, F['b1'] + 6, F['m2'] - 4, 0.26, 0.17)
label('VERANO: LARGO Y ALTO', OC, (BX, BY - 0.2, BZ + 0.82), 1.3, F['m2'] + 6, TOTAL + 10, 0.2, 0.1)
label('INVIERNO: CORTO Y BAJO', BC, (BX, BY - 0.2, BZ - 0.56), 1.35, F['b2'] + 6, TOTAL + 10, 0.2, 0.1)
label('21 DE DICIEMBRE', OC, (-0.1, -1.75, 2.1), 1.2, F['b3'] + 4, F['m4'] - 4, 0.26, 0.14)
label('EL DÍA MÁS CORTO', BC, (-0.1, -1.75, 1.82), 1.2, F['b3'] + 40, F['m4'] - 4, 0.24, 0.13)
label('+ LUZ CADA DÍA', GC, (BX, BY - 0.25, BZ + 0.15), 0.95, G0 + 30, TOTAL + 10, 0.2, 0.11)

moki = make('moki', 1.3)
bopi = make('bopi', 1.15)
dress(moki, 'moki', COSTUME, 1)
dress(bopi, 'bopi', COSTUME, 0)
MK = Vector((-0.8, -1.2, Z0))
BP = Vector((0.15, -1.35, Z0))
T.place(moki, 0, MK)
T.turn(moki, 0, 20)
T.place(bopi, 0, BP)
T.turn(bopi, 0, -20)
gesture(moki, 'hops', F['m1'] + 4)
T.arm(bopi, 'R', F['m2'], 0, None)
T.arm(bopi, 'R', F['b2'] + 4, fwd=-90, out=30)
T.arm(bopi, 'R', F['b2'] + 60, fwd=-90, out=30)
T.rest_arm(bopi, 'R', F['b2'] + 70)
T.turn(moki, F['m3'], 20)
T.turn(moki, F['m3'] + 10, -10)
T.turn(moki, LON + 40, -10)
T.turn(moki, LON + 50, 20)
gesture(moki, 'hops', LON + 28)
gesture(bopi, 'breathe', F['b3'] + 4)
gesture(moki, 'hops', F['m4'] + D['m4'] + 4)
C.wave(moki, 'R', TOTAL - 44, cycles=2, period=9)
C.wave(bopi, 'L', TOTAL - 44, cycles=2, period=9)

OP = ((1.5, -0.9, 1.0), (1.8, 3.2, 0.8), 28)
W = ((0.0, -4.6, 1.6), (0.0, -0.6, 1.15), 22)
BD = ((BX, -1.5, 2.3), (BX, BY, BZ - 0.15), 20)
TR = ((1.2, -1.6, 1.2), (AX, AY, 0.85), 24)
CAL = ((-0.1, -4.0, 1.7), (-0.1, -1.0, 1.35), 23)
for a, b, pose in ((0, 44, OP), (48, F['m2'] - 2, W), (F['m2'], F['m3'] - 4, BD), (F['m3'] - 2, F['b3'] - 4, TR),
                   (F['b3'] - 2, F['m4'] - 4, CAL), (F['m4'] - 2, TOTAL - 50, BD), (TOTAL - 48, TOTAL - 1, W)):
    camkey(a, pose)
    camkey(b, pose)

T.lines(EID, LINES)
T.blinks(moki, (60, 190, 340, 480, 620, 760, 920))
T.blinks(bopi, (90, 230, 380, 530, 680, 830, 960))
