from stage import *
import random
import ep_tools as T
from props.lib import spawn, auto_dress, M, glyph
from props.costumes import dress
from episodes.nav_look import winter, snow
from episodes.nav26_08_plan import *
from episodes import nav_kit as N
EID = 'nav26_08'
Z0 = 0.08
auto_dress(EID, ENV)
winter(dusk=True)
snow(TOTAL, n=40, speed=0.008)
F = {l[0]: l[3] for l in LINES}
D = {l[0]: int(T.dur(f'ep_{EID}_{l[0]}', l[2]) * FPS) for l in LINES}
rnd = random.Random(3112)
BELLS = [658 + 11 * k for k in range(12)]

STAR = M((1.0, 0.92, 0.6), rough=0.3, emit=2.5)
for k in range(14):
    s = C.sphere('star', (rnd.uniform(-2.2, 2.2), 3.6, rnd.uniform(2.4, 3.6)), (0.035, 0.035, 0.035), STAR, None, 10)
    N.show(s, 2 + 2 * k, None, 0.035)

CX, CY, CZ = 0.0, 0.9, 2.0
WOOD = M((0.55, 0.34, 0.2), rough=0.6, coat=0.3)
GOLDM = M(N.GOLD, rough=0.25, coat=0.8, emit=0.2)
INK = M((0.12, 0.15, 0.3), rough=0.4, coat=0.5)
C.tube('post', [(CX, CY + 0.06, Z0), (CX, CY + 0.06, CZ - 0.4)], 0.07, WOOD, None)
C.rounded_box('foot', (CX, CY + 0.06, Z0 + 0.04), (0.5, 0.4, 0.08), 0.03, WOOD, None)
clk = C.empty('reloj', None, (CX, CY, CZ))
C.sphere('face', (0, 0, 0), (0.5, 0.05, 0.5), M((0.99, 0.97, 0.9), rough=0.5, coat=0.3, emit=0.18), clk, 48)
rim = C.empty('rim', clk, (0, 0, 0))
C.lathe('r', [(0.0, 0.5), (0.04, 0.53), (0.0, 0.57)], GOLDM, rim, segs=64)
rim.rotation_euler = (math.radians(90), 0, 0)
for h in range(1, 13):
    a = math.radians(30 * h)
    glyph(str(h), 0.1 if h < 10 else 0.085, 0.01, INK, clk, (0.39 * math.sin(a), -0.055, 0.39 * math.cos(a) - 0.035))
LAMP = M((1.0, 0.8, 0.25), rough=0.3, emit=2.0)
for k, f in enumerate(BELLS):
    a = math.radians(30 * (k + 1))
    l = C.sphere('lamp', (0.65 * math.sin(a), -0.02, 0.65 * math.cos(a)), (0.05, 0.05, 0.05), LAMP, clk, 14)
    N.show(l, f, None, 0.05)
C.sphere('hub', (0, -0.07, 0), (0.04, 0.02, 0.04), GOLDM, clk, 16)
hh = C.empty('hour', clk, (0, -0.06, 0))
C.rounded_box('h', (0, 0, 0.12), (0.05, 0.015, 0.25), 0.01, INK, hh)
mh = C.empty('minute', clk, (0, -0.065, 0))
C.rounded_box('m', (0, 0, 0.17), (0.035, 0.015, 0.36), 0.01, M((0.75, 0.1, 0.12), rough=0.4, coat=0.5), mh)
for o, a0 in ((hh, 357.5), (mh, 330.0)):
    K(o, 'rotation_euler', 0, (0, math.radians(a0), 0))
    K(o, 'rotation_euler', F['r1'], (0, math.radians(a0), 0))
    K(o, 'rotation_euler', BELLS[0] - 6, (0, math.radians(360), 0))
K(clk, 'scale', BELLS[0] - 4, (1, 1, 1))
for f in BELLS:
    K(clk, 'scale', f, (1, 1, 1))
    K(clk, 'scale', f + 3, (1.05, 1.05, 1.05))
    K(clk, 'scale', f + 9, (1, 1, 1))

PX, PY = 0.0, -1.95
ped = C.empty('ped', None, (PX, PY, Z0))
C.rounded_box('p', (0, 0, 0.2), (0.6, 0.45, 0.4), 0.04, M((0.9, 0.3, 0.3), rough=0.5, coat=0.4), ped)
spawn('snack_plate', 1, 81, 'pastel', (0, 0, 0.42), 1.3, 0, ped)
GR = M((0.62, 0.85, 0.42), rough=0.25, coat=0.8, emit=0.08)
for k in range(12):
    a = 2 * math.pi * k / 12
    r_ = 0.13 if k % 2 else 0.07
    C.sphere('uva', (r_ * math.cos(a), r_ * math.sin(a), 0.47), (0.035, 0.035, 0.022), GR, ped, 14)
N.show(ped, F['l1'] + 6, F['m2'] - 2, 1.0)

B, O, G, R = N.BLUE, N.ORANGE, N.GREEN, N.RED
N.label('NOCHEVIEJA', B, (0.0, -1.75, 2.2), 1.0, F['m1'] + 20, F['r1'] - 4, 0.26, 0.15)
N.label('LA ÚLTIMA NOCHE DEL AÑO', O, (0.0, -1.75, 1.96), 1.35, F['m1'] + 36, F['t1'] + 40, 0.2, 0.09)
N.label('31 DE DICIEMBRE', R, (0.0, -1.75, 1.96), 1.1, F['t1'] + 44, F['r1'] - 4, 0.22, 0.11)
lc = N.label('12 CAMPANADAS', B, (CX, CY - 0.2, 1.3), 1.1, F['r1'] + 40, F['o1'] - 4, 0.22, 0.12)
lc.rotation_euler = (math.radians(-35), 0, 0)
N.label('¡CON PALMADAS!', G, (0.0, -1.75, 2.15), 1.05, F['o1'] + 10, F['l1'] - 4, 0.24, 0.13)
N.label('12 UVAS', G, (PX, PY + 0.1, 1.25), 0.65, F['l1'] + 30, F['g1'] - 4, 0.2, 0.11)
N.label('PELADAS Y PARTIDAS', O, (PX, PY + 0.1, 1.45), 1.1, F['g1'] + 10, F['m2'] - 4, 0.19, 0.09)
N.label('POR UN ADULTO', B, (PX, PY + 0.1, 1.25), 0.9, F['g1'] + 30, F['m2'] - 4, 0.19, 0.09)
N.label('¡SIN PRISA!', R, (PX, PY + 0.1, 1.05), 0.75, F['g1'] + 60, F['m2'] - 4, 0.19, 0.1)
N.label('¡AÑO NUEVO!', G, (0.0, -1.75, 2.2), 0.95, F['b1'] + 20, F['p2'] - 4, 0.26, 0.15)
N.label('¡FELIZ AÑO NUEVO!', R, (0.0, -1.75, 2.2), 1.25, F['p2'] + 4, TOTAL + 10, 0.28, 0.15)

CONF = [M(c, rough=0.3, coat=0.6, emit=0.3) for c in ((1.0, 0.3, 0.3), (1.0, 0.85, 0.25), (0.35, 0.65, 1.0), (0.4, 0.85, 0.4), (1.0, 0.55, 0.85))]
for k in range(50):
    x, y, z = rnd.uniform(-1.4, 1.4), rnd.uniform(-1.9, 0.2), rnd.uniform(2.6, 3.4)
    c = C.empty('confp', None, (x, y, z))
    C.rounded_box('conf', (0, 0, 0), (0.05, 0.012, 0.035), 0.004, CONF[k % 5], c)
    f0 = 966 + rnd.randint(0, 10)
    N.show(c, f0, None, 1.0)
    K(c, 'location', f0, (x, y, z))
    K(c, 'location', TOTAL, (x + rnd.uniform(-0.3, 0.3), y, z - rnd.uniform(1.4, 2.2)))
    K(c, 'rotation_euler', f0, (0, 0, 0))
    K(c, 'rotation_euler', TOTAL, (rnd.uniform(3, 9), rnd.uniform(3, 9), 0))

CAST = [('moki', -1.0, -1.3, 0.95, 0), ('tuki', -0.35, -1.4, 1.0, 1), ('bolita', 0.35, -1.4, 0.92, 2), ('ruki', 1.0, -1.3, 0.95, 0),
        ('luma', -1.25, -0.2, 1.15, 1), ('pimo', -0.7, -0.25, 1.15, 2), ('bopi', 0.7, -0.25, 1.2, 1), ('gruno', 1.25, -0.2, 1.2, 2)]
C.rounded_box('riser', (0, -0.2, Z0 + 0.22), (3.4, 0.7, 0.44), 0.05, M((0.62, 0.22, 0.3), rough=0.5, coat=0.4), None)
CH = {}
for cid, x, y, h, v in CAST:
    ch = make(cid, h)
    dress(ch, cid, COSTUME, v)
    T.place(ch, 0, Vector((x, y, Z0 + (0.44 if y > -1 else 0))))
    T.turn(ch, 0, -12 * x)
    CH[cid] = ch
gesture(CH['moki'], 'hops', F['m1'] + 4)
T.arm(CH['tuki'], 'R', F['t1'] + 10, fwd=-80, out=40)
T.rest_arm(CH['tuki'], 'R', F['t1'] + 70)
gesture(CH['ruki'], 'sway', F['r1'] + 4)
gesture(CH['bolita'], 'bounce', F['o1'] + 4)
gesture(CH['luma'], 'breathe', F['l1'] + 4)
gesture(CH['gruno'], 'sway', F['g1'] + 4)
gesture(CH['moki'], 'bounce', F['m2'] + 4)
for f in BELLS[::3]:
    for cid in ('moki', 'tuki', 'bolita', 'ruki', 'luma', 'pimo', 'bopi', 'gruno'):
        gesture(CH[cid], 'hops', f)
for f in BELLS:
    for cid in ('moki', 'tuki', 'bolita', 'ruki'):
        for side in ('L', 'R'):
            T.arm(CH[cid], side, f - 2, fwd=-75, out=50)
            T.arm(CH[cid], side, f + 3, fwd=-75, out=5)
for cid in ('moki', 'tuki', 'bolita', 'ruki'):
    for side in ('L', 'R'):
        T.rest_arm(CH[cid], side, BELLS[-1] + 12)
gesture(CH['bopi'], 'breathe', F['b1'] + 4)
PB = Vector((-0.7, -0.25, Z0 + 0.44))
T.place(CH['pimo'], F['p2'] - 26, PB)
T.place(CH['pimo'], F['p2'] - 16, Vector((-0.3, -1.0, Z0 + 0.7)))
T.place(CH['pimo'], F['p2'] - 6, Vector((0.0, -1.8, Z0)))
gesture(CH['pimo'], 'hops', F['p2'] + 2)
for k, cid in enumerate(('moki', 'tuki', 'bolita', 'ruki', 'luma', 'pimo', 'bopi', 'gruno')):
    C.wave(CH[cid], 'R' if k % 2 else 'L', TOTAL - 60 + 2 * k, cycles=2, period=9)

W = ((0.0, -4.4, 1.75), (0.0, -0.5, 1.3), 22)
OP = ((0.0, -1.6, 2.05), (CX, CY, 1.85), 26)
CLK = ((0.0, -1.0, 2.6), (CX, CY, 1.8), 24)
PL = ((PX, PY - 1.6, 1.35), (PX, PY + 0.1, 0.8), 26)
for a, b, pose in ((0, 30, OP), (34, F['r1'] - 4, W), (F['r1'] - 2, F['o1'] - 4, CLK), (F['o1'] - 2, F['l1'] - 4, W),
                   (F['l1'] - 2, F['m2'] - 4, PL), (F['m2'] - 2, BELLS[-1] + 14, CLK), (BELLS[-1] + 16, TOTAL - 1, W)):
    camkey(a, pose)
    camkey(b, pose)

T.lines(EID, LINES)
for k, cid in enumerate(CH):
    T.blinks(CH[cid], tuple(60 + 23 * k + 130 * j for j in range(7)))
