from stage import *
import random
import ep_tools as T
from props.lib import spawn, auto_dress, M, _note
from props.costumes import dress
from episodes.nav_look import winter
from episodes.nav26_05_plan import *
from episodes import nav_kit as N
EID = 'nav26_05'
Z0 = 0.08
auto_dress(EID, ENV)
winter(dusk=True)
F = {l[0]: l[3] for l in LINES}
D = {l[0]: int(T.dur(f'ep_{EID}_{l[0]}', l[2]) * FPS) for l in LINES}
rnd = random.Random(2412)

MOON = M((1.0, 0.95, 0.78), rough=0.3, emit=2.2)
C.sphere('moon', (1.25, 3.4, 2.9), (0.3, 0.3, 0.3), MOON, None, 32)
STAR = M((1.0, 0.92, 0.6), rough=0.3, emit=2.5)
for k in range(14):
    s = C.sphere('star', (rnd.uniform(-2.2, 2.2), 3.6, rnd.uniform(2.3, 3.6)), (0.035, 0.035, 0.035), STAR, None, 10)
    N.show(s, 4 + 2 * k, None, 0.035)

WOOD = M((0.55, 0.34, 0.2), rough=0.6, coat=0.3)
SB = C.empty('aparador', None, (0, 0.95, Z0))
C.rounded_box('sb', (0, 0, 0.33), (2.5, 0.45, 0.66), 0.04, WOOD, SB)
TOPZ = Z0 + 0.66

cal = N.calendar((-0.75, 0.9, TOPZ), '24', 'DIC', 2.3)
N.show(cal, 6, None, 2.3)
ring = N.ring((-0.75, 0.74, TOPZ + 0.53), F['p6'] + 30, N.RED, 0.26)

STRAW = M((0.86, 0.68, 0.32), rough=0.7)
ROOF = M((0.45, 0.26, 0.14), rough=0.6, coat=0.2)
bel = C.empty('belen', None, (0.78, 0.95, TOPZ))
C.rounded_box('floor', (0, 0, 0.03), (0.7, 0.36, 0.06), 0.02, STRAW, bel)
for x in (-0.3, 0.3):
    C.tube('post', [(x, -0.12, 0.05), (x, -0.12, 0.42)], 0.025, ROOF, bel)
C.rounded_box('back', (0, 0.12, 0.25), (0.62, 0.04, 0.42), 0.02, ROOF, bel)
for sx in (-1, 1):
    r = C.rounded_box('roof', (sx * 0.18, 0, 0.5), (0.42, 0.42, 0.05), 0.02, ROOF, bel)
    r.rotation_euler = (0, math.radians(sx * 28), 0)
C.sphere('estrella', (0, 0, 0.78), (0.07, 0.03, 0.07), STAR, bel, 16)
N.show(bel, F['l2'] + 10, None, 1.0)

TX, TY = 1.75, -0.55
TT = M((0.86, 0.3, 0.26), rough=0.5, coat=0.4)
tab = C.empty('mesa', None, (TX, TY, Z0))
C.rounded_box('top', (0, 0, 0.5), (1.2, 0.7, 0.06), 0.02, M((0.97, 0.95, 0.9), rough=0.5), tab)
C.rounded_box('cloth', (0, 0, 0.47), (1.24, 0.74, 0.04), 0.02, TT, tab)
for x in (-0.52, 0.52):
    for y in (-0.28, 0.28):
        C.tube('leg', [(x, y, 0), (x, y, 0.46)], 0.03, WOOD, tab)
for k, x in enumerate((-0.38, 0.0, 0.38)):
    spawn('snack_plate', k % 3, 40 + k, 'pastel', (x, -0.12, 0.53), 0.75, 0, tab)
spawn('bread_basket', 0, 7, 'pastel', (0.0, 0.18, 0.53), 0.7, 0, tab)
N.show(tab, F['b1'] + 8, None, 1.0)
for k, x in enumerate((-0.42, 0.42)):
    m_ = spawn('mug', k, 60 + k, 'pastel', (x, 0.2, 0.53), 0.8, 0, tab)
    N.show(m_, F['p2'] + 30 + 8 * k, None, 0.8)

NOTE = M((0.95, 0.75, 0.2), rough=0.3, coat=0.6, emit=0.5)
for k, (x, z) in enumerate(((0.45, 1.75), (0.85, 1.95), (0.6, 2.2))):
    n = _note(f'n{k}', None, (x, -1.25, z), 0.9, NOTE, k == 1)
    N.show(n, F['b2'] + 20 + 8 * k, F['l3'] - 2, 1.0)
    K(n, 'location', F['b2'] + 20 + 8 * k, (x, -1.25, z))
    K(n, 'location', F['l3'] - 2, (x + 0.1, -1.25, z + 0.25))

B, O, G = N.BLUE, N.ORANGE, N.GREEN
N.label('NOCHEBUENA', B, (0.0, -1.75, 2.1), 1.05, F['l1'] + 6, F['b1'] - 4, 0.26, 0.15)
N.label('LA NOCHE ANTES DE NAVIDAD', O, (0.0, -1.75, 1.82), 1.45, F['l1'] + 34, F['b1'] - 4, 0.2, 0.09)
N.label('CENAR JUNTOS', G, (TX - 0.1, TY - 0.45, 1.25), 0.95, F['b1'] + 30, F['p2'] + 16, 0.22, 0.12)
N.label('CON LOS ABUELOS', O, (TX - 0.1, TY - 0.45, 1.25), 1.05, F['p2'] + 24, F['l2'] - 4, 0.22, 0.11)
N.label('UN BELÉN', B, (0.78, 0.6, 1.75), 0.75, F['l2'] + 30, F['b2'] - 4, 0.22, 0.12)
N.label('CANTAR JUNTOS', G, (-0.05, -1.75, 2.1), 1.0, F['b2'] + 24, F['l3'] - 4, 0.24, 0.13)
N.label('CADA FAMILIA', B, (0.0, -1.75, 2.12), 0.95, F['l3'] + 6, F['p7'] - 4, 0.24, 0.13)
N.label('A SU MANERA', O, (0.0, -1.75, 1.86), 0.95, F['l3'] + 20, F['p7'] - 4, 0.22, 0.12)
N.label('NOCHEBUENA', B, (-0.75, 0.5, 2.13), 0.95, F['p7'] + 20, TOTAL + 10, 0.22, 0.12)
N.label('NOCHE DEL 24', O, (-0.75, 0.5, 1.9), 0.95, F['p7'] + 40, TOTAL + 10, 0.22, 0.12)

pimo = make('pimo', 1.3)
luma = make('luma', 1.3)
bopi = make('bopi', 1.15)
dress(pimo, 'pimo', COSTUME, 0)
dress(luma, 'luma', COSTUME, 1)
dress(bopi, 'bopi', COSTUME, 2)
T.place(pimo, 0, Vector((-0.85, -1.25, Z0)))
T.turn(pimo, 0, 20)
T.place(luma, 0, Vector((0.0, -1.45, Z0)))
T.place(bopi, 0, Vector((0.8, -1.25, Z0)))
T.turn(bopi, 0, -20)
gesture(pimo, 'hops', F['p6'] + 4)
T.arm(pimo, 'R', F['p6'] + 24, fwd=-80, out=40)
T.rest_arm(pimo, 'R', F['p6'] + 70)
gesture(luma, 'sway', F['l1'] + 4)
T.turn(bopi, F['b1'], -45)
T.arm(bopi, 'L', F['b1'] + 10, fwd=-80, out=30)
T.rest_arm(bopi, 'L', F['b1'] + 60)
T.turn(bopi, F['b1'] + 80, -20)
gesture(pimo, 'bounce', F['p2'] + 6)
T.turn(luma, F['l2'], 25)
T.arm(luma, 'R', F['l2'] + 8, fwd=-80, out=30)
T.rest_arm(luma, 'R', F['l2'] + 60)
T.turn(luma, F['l2'] + 70, 0)
gesture(bopi, 'sway', F['b2'] + 4)
gesture(luma, 'sway', F['b2'] + 10)
gesture(pimo, 'sway', F['b2'] + 16)
gesture(luma, 'breathe', F['l3'] + 4)
gesture(pimo, 'hops', F['p7'] + 4)
for ch, side in ((pimo, 'R'), (luma, 'L'), (bopi, 'L')):
    C.wave(ch, side, TOTAL - 44, cycles=2, period=9)

OP = ((-0.75, -1.1, 1.45), (-0.75, 0.9, 1.15), 26)
W = ((0.0, -4.6, 1.6), (0.0, -0.6, 1.15), 22)
CAL = ((-0.1, -4.0, 1.7), (-0.1, -1.0, 1.35), 23)
TB = ((2.05, -2.7, 1.4), (TX, TY, 0.72), 24)
BL = ((0.78, -1.0, 1.4), (0.78, 0.95, 1.05), 26)
HI = ((-0.75, -0.6, 1.5), (-0.75, 0.9, 1.4), 20)
for a, b, pose in ((0, 40, OP), (44, F['l1'] - 4, W), (F['l1'] - 2, F['b1'] - 4, CAL), (F['b1'] - 2, F['l2'] - 4, TB),
                   (F['l2'] - 2, F['b2'] - 4, BL), (F['b2'] - 2, F['l3'] - 4, W), (F['l3'] - 2, F['p7'] - 4, CAL),
                   (F['p7'] - 2, TOTAL - 50, HI), (TOTAL - 48, TOTAL - 1, W)):
    camkey(a, pose)
    camkey(b, pose)

T.lines(EID, LINES)
T.blinks(pimo, (60, 190, 340, 480, 620, 760, 900))
T.blinks(luma, (90, 230, 380, 530, 680, 830))
T.blinks(bopi, (120, 270, 420, 570, 720, 870))
