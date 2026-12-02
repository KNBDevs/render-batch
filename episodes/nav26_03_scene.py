from stage import *
from episodes.nav26_03_plan import *
import random
import ep_tools as T
from props.lib import spawn, auto_dress, M, MA, glyph
from props.costumes import dress
from episodes.nav_look import winter, snow
EID = 'nav26_03'
Z0 = 0.08
auto_dress(EID, ENV)
winter()
snow(TOTAL, n=70, speed=0.009)
F = {l[0]: l[3] for l in LINES}
D = {l[0]: int(T.dur(f'ep_{EID}_{l[0]}', l[2]) * FPS) for l in LINES}
rnd = random.Random(1503)

FUR = M((0.46, 0.33, 0.24), rough=0.85, coat=0.1)
BELLY = M((0.72, 0.62, 0.52), rough=0.85, coat=0.1)
MANE = M((0.92, 0.88, 0.8), rough=0.9, coat=0.05)
HOOF = M((0.18, 0.14, 0.13), rough=0.5, coat=0.4)
ANT = M((0.82, 0.7, 0.52), rough=0.6, coat=0.2)
NOSE = M((0.2, 0.15, 0.15), rough=0.3, coat=0.6)
EYE = M((0.08, 0.06, 0.07), rough=0.2, coat=1.0)
HI = M((1, 1, 1), rough=0.2, emit=1.0)
SNOW = M((0.95, 0.97, 1.0), rough=0.7, coat=0.1, emit=0.06)
PRINT = M((0.38, 0.5, 0.78), rough=0.8)


def hoof(name, parent, loc, w):
    o = C.empty(name, parent, loc)
    for sg in (-1, 1):
        C.sphere('h', (0, sg * w * 0.27, 0), (w * 0.5, w * 0.24, w * 0.16), HOOF, o, 24)
    return o


def antler(parent, sg):
    a = C.empty('ant', parent, (0.02, sg * 0.07, 0.12))
    main = [(0, 0, 0), (0.05, sg * 0.1, 0.16), (0.16, sg * 0.2, 0.32), (0.3, sg * 0.24, 0.42)]
    C.tube('m', main, 0.032, ANT, a)
    for p, d in (((0.05, sg * 0.1, 0.16), (-0.08, sg * 0.12, 0.26)), ((0.16, sg * 0.2, 0.32), (0.08, sg * 0.3, 0.46)), ((0.3, sg * 0.24, 0.42), (0.28, sg * 0.32, 0.54))):
        C.tube('t', [p, d], 0.018, ANT, a)
    return a


rein = C.empty('reindeer', None, (0.25, 0.25, Z0), (0, 0, math.radians(28)))
rein.scale = (1.25, 1.25, 1.25)
body = C.empty('rbody', rein, (0, 0, 0.8))
C.sphere('b', (0, 0, 0), (0.5, 0.31, 0.32), FUR, body, 48)
C.sphere('belly', (0.02, 0, -0.12), (0.4, 0.22, 0.17), BELLY, body, 32)
C.sphere('tail', (0.5, 0, 0.1), (0.07, 0.06, 0.08), MANE, body, 16)
FEET = []
for x in (-0.32, 0.32):
    for y in (-0.15, 0.15):
        lg = C.empty('leg', rein, (x, y, 0.7))
        C.tube('l', [(0, 0, 0), (0, 0, -0.5), (0, 0, -0.62)], 0.075, FUR, lg)
        C.tube('sock', [(0, 0, -0.5), (0, 0, -0.62)], 0.082, MANE, lg)
        FEET.append(hoof('hf', lg, (-0.02, 0, -0.65), 0.24))
neck = C.empty('neck', rein, (-0.36, 0, 0.92))
C.tube('n', [(0, 0, 0), (-0.12, 0, 0.24), (-0.2, 0, 0.42)], 0.15, FUR, neck)
mane = C.empty('mane', neck, (0, 0, 0))
for k in range(60):
    u = rnd.random()
    a = rnd.uniform(-1.4, 1.4)
    C.sphere('mn', (-0.1 - 0.1 * u - 0.07 * math.cos(a), 0.12 * math.sin(a), -0.04 + 0.26 * u + rnd.uniform(-0.02, 0.02)),
             (0.06, 0.06, 0.07), MANE, mane, 12)
head = C.empty('rhead', neck, (-0.24, 0, 0.5))
C.sphere('hd', (0, 0, 0), (0.17, 0.14, 0.15), FUR, head, 32)
C.sphere('mz', (-0.15, 0, -0.06), (0.12, 0.1, 0.09), BELLY, head, 32)
C.sphere('nose', (-0.26, 0, -0.04), (0.035, 0.05, 0.035), NOSE, head, 16)
for sg in (-1, 1):
    C.sphere('ear', (0.06, sg * 0.15, 0.1), (0.07, 0.03, 0.035), FUR, head, 16, (0, 0, math.radians(sg * 30)))
    C.sphere('eye', (-0.08, sg * 0.105, 0.05), (0.032, 0.03, 0.036), EYE, head, 16)
    C.sphere('gl', (-0.105, sg * 0.11, 0.065), (0.009, 0.009, 0.01), HI, head, 8)
    antler(head, sg)
for f in range(0, TOTAL, 48):
    K(head, 'rotation_euler', f, (0, math.radians(4), 0))
    K(head, 'rotation_euler', f + 24, (0, math.radians(-3), 0))
for f in range(0, TOTAL, 40):
    K(body, 'scale', f, (1, 1, 1))
    K(body, 'scale', f + 20, (1.0, 1.03, 1.03))

SX, SY = 0.0, -2.05
TOPZ = Z0 + 0.26
slab = C.empty('slab', None, (SX, SY, Z0))
C.rounded_box('s', (0, 0, 0.13), (1.5, 0.62, 0.26), 0.08, SNOW, slab)
for k in range(9):
    C.sphere('lump', (rnd.uniform(-0.7, 0.7), rnd.uniform(-0.28, 0.28), 0.26), (0.08, 0.06, 0.025), SNOW, slab, 12)


def print_mark(parent, loc, w, deep=False):
    o = C.empty('pr', parent, loc)
    if deep:
        C.sphere('p', (0, 0, 0), (w * 0.5, w * 0.5, 0.01), M((0.12, 0.18, 0.4), rough=0.9), o, 24)
    else:
        for sg in (-1, 1):
            C.sphere('p', (sg * w * 0.27, 0, 0), (w * 0.24, w * 0.5, 0.01), PRINT, o, 24)
    return o


for x, y in ((-0.55, 0.12), (-0.2, 0.2), (0.15, 0.12), (0.5, 0.2)):
    print_mark(slab, (x, y, 0.27), 0.24)

HX, PX = -0.38, 0.4
DY = -0.12
P0 = F['b3'] + 6
P1 = P0 + 18
P2 = P1 + 20
P3 = F['b3'] + D['b3'] - 30
wide = C.empty('wide', None, (HX, SY + DY, TOPZ + 0.9))
C.tube('leg', [(0, 0, 0.04), (0, 0, 0.5)], 0.06, MANE, wide)
hoof('hf', wide, (0, 0, 0.03), 0.36).rotation_euler = (0, 0, math.radians(90))
small = C.empty('small', None, (PX, SY + DY, TOPZ + 0.9))
C.tube('leg', [(0, 0, 0.0), (0, 0, 0.5)], 0.05, M((0.98, 0.72, 0.3), rough=0.5), small)
C.sphere('ft', (0, 0, 0.0), (0.065, 0.065, 0.03), M((0.98, 0.72, 0.3), rough=0.5), small, 20)
for o, sink in ((wide, 0.0), (small, 0.22)):
    K(o, 'scale', 0, (0, 0, 0))
    T.pop_in(o, P0, 1.0, 8)
    K(o, 'location', P0, (o.location.x, o.location.y, TOPZ + 0.6))
    K(o, 'location', P1, (o.location.x, o.location.y, TOPZ + 0.01))
    K(o, 'location', P2, (o.location.x, o.location.y, TOPZ + 0.01 - sink))
    K(o, 'location', P3, (o.location.x, o.location.y, TOPZ + 0.01 - sink))
    K(o, 'location', P3 + 14, (o.location.x, o.location.y, TOPZ + 0.6))
    T.pop_out(o, F['r4'] - 6, 1.0, 6)
wp = print_mark(None, (HX, SY + DY, TOPZ + 0.003), 0.36)
wp.rotation_euler = (0, 0, math.radians(90))
dp = print_mark(None, (PX, SY + DY, TOPZ + 0.003), 0.14, deep=True)
for o in (wp, dp):
    K(o, 'scale', 0, (0, 0, 0))
    K(o, 'scale', P3 + 4, (0, 0, 0))
    K(o, 'scale', P3 + 5, (1, 1, 1))
    set_interp(o, 'CONSTANT')


def label(txt, rgb, loc, w, f_in, f_out, h=0.27, sz=0.2):
    e = C.empty('lab', None, loc)
    C.rounded_box('card', (0, 0, 0), (w, 0.03, h), 0.5, M((1.0, 0.98, 0.94), rough=0.5, coat=0.3, emit=0.15), e)
    glyph(txt, sz, 0.012, M(rgb, rough=0.35, coat=0.5, emit=0.15), e, (0, -0.022, -0.004))
    T.pop_in(e, f_in, 1.0, 8)
    T.pop_out(e, f_out, 1.0, 6)
    return e


BC, OC, GC = (0.04, 0.14, 0.55), (0.7, 0.2, 0.02), (0.05, 0.42, 0.15)
label('RENO', OC, (-0.15, -1.75, 2.25), 0.7, F['b1'] + 6, F['r2'] - 4, 0.3, 0.22)
label('VIVE EN EL FRÍO', BC, (-0.15, -1.75, 1.92), 1.2, F['b1'] + 60, F['r2'] - 4, 0.24, 0.15)
for f in range(F['b2'] + 10, F['b2'] + 90, 16):
    K(mane, 'scale', f, (1, 1, 1))
    K(mane, 'scale', f + 8, (1.18, 1.18, 1.12))
K(mane, 'scale', F['b2'] + 96, (1, 1, 1))
label('PELO ESPESO', BC, (-0.26, -1.6, 1.52), 0.5, F['b2'] + 8, F['r3'] - 6, 0.12, 0.072)
label('¡SU ABRIGO!', OC, (-0.26, -1.6, 1.38), 0.48, F['b2'] + 50, F['r3'] - 6, 0.12, 0.072)
label('HUELLAS ANCHAS', BC, (0.0, SY - 0.42, TOPZ + 0.04), 1.2, F['r3'] + 10, F['b3'] - 2, 0.22, 0.14)
label('ANCHA', GC, (HX, SY - 0.2, TOPZ + 0.95), 0.62, P2 + 4, F['r4'] - 6, 0.18, 0.11)
label('NO SE HUNDE', GC, (HX, SY - 0.2, TOPZ + 0.76), 0.75, P2 + 14, F['r4'] - 6, 0.16, 0.095)
label('PEQUEÑA', OC, (PX, SY - 0.2, TOPZ + 0.95), 0.66, P2 + 4, F['r4'] - 6, 0.18, 0.11)
label('SE HUNDE', OC, (PX, SY - 0.2, TOPZ + 0.76), 0.66, P2 + 14, F['r4'] - 6, 0.16, 0.095)
label('PELO ESPESO', BC, (0.0, -1.95, 2.12), 1.05, F['r4'] + 10, TOTAL + 10, 0.24, 0.15)
label('PEZUÑAS ANCHAS', GC, (0.0, -1.95, 1.84), 1.25, F['r4'] + 40, TOTAL + 10, 0.24, 0.15)

ruki = make('ruki', 1.15)
bopi = make('bopi', 1.15)
dress(ruki, 'ruki', COSTUME, 1)
dress(bopi, 'bopi', COSTUME, 2)
RK = Vector((-0.85, -1.15, Z0))
BP = Vector((0.85, -1.2, Z0))
T.place(ruki, 0, RK)
T.turn(ruki, 0, 25)
T.place(bopi, 0, BP)
T.turn(bopi, 0, -30)
for f, z in ((0, 0), (10, 14), (70, 14), (84, 0)):
    K(ruki['spin'], 'rotation_euler', f, (math.radians(-z), 0, math.radians(25)))
gesture(ruki, 'hops', F['r1'] + 30)
T.arm(ruki, 'R', F['r1'], 0, None)
T.arm(ruki, 'R', F['r1'] + 8, fwd=-110, out=25)
T.arm(ruki, 'R', F['r1'] + 50, fwd=-110, out=25)
T.rest_arm(ruki, 'R', F['r1'] + 60)
gesture(ruki, 'breathe', F['r2'])
T.arm(bopi, 'L', F['b2'], 0, None)
T.arm(bopi, 'L', F['b2'] + 8, fwd=-80, out=40)
T.arm(bopi, 'L', F['b2'] + 70, fwd=-80, out=40)
T.rest_arm(bopi, 'L', F['b2'] + 80)
gesture(ruki, 'hops', F['r4'] + D['r4'] + 4)
C.wave(ruki, 'L', TOTAL - 44, cycles=2, period=9)
C.wave(bopi, 'R', TOTAL - 44, cycles=2, period=9)

OP = ((0.1, -2.15, 1.45), (-0.3, 0.0, 1.5), 19)
W = ((0.0, -4.4, 1.55), (0.0, -0.9, 1.2), 22)
WR = ((-0.3, -3.6, 1.4), (-0.35, -0.9, 1.05), 22)
FURP = ((-0.15, -2.4, 1.85), (-0.45, -0.25, 1.38), 30)
PR = ((0.0, -3.3, 1.75), (0.0, SY + 0.05, TOPZ), 26)
DM = ((0.0, -4.4, 1.3), (0.0, SY, TOPZ + 0.4), 26)
for a, b, pose in ((0, 34, OP), (38, F['r2'] - 4, W), (F['r2'] - 2, F['b2'] - 4, WR), (F['b2'] - 2, F['r3'] - 4, FURP),
                   (F['r3'] - 2, F['b3'] - 2, PR), (F['b3'], F['r4'] - 4, DM), (F['r4'] - 2, TOTAL - 1, W)):
    camkey(a, pose)
    camkey(b, pose)

T.lines(EID, LINES)
T.blinks(ruki, (60, 180, 330, 480, 610, 760, 900))
T.blinks(bopi, (90, 220, 370, 520, 680, 820, 960))
