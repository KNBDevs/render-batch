from stage import *
from episodes.edu_02_plan import *
import random
import ep_tools as T
from props.lib import spawn, auto_dress, M, MA, glyph
from props.costumes import dress
from episodes.nav_look import winter
EID = 'edu_02'
Z0 = 0.08
auto_dress(EID, ENV)
winter()
F = {l[0]: l[3] for l in LINES}
D = {l[0]: int(T.dur(f'ep_{EID}_{l[0]}', l[2]) * FPS) for l in LINES}
rnd = random.Random(1702)

TX, TY = 0.0, -1.45
spawn('low_table', 0, 7201, 'pastel', (TX, TY, Z0), 1.0, 0)
TOP = Z0 + 0.62
PLATE = M((0.08, 0.12, 0.3), rough=0.6, coat=0.5)
ICE = MA((0.3, 0.62, 1.0), 0.88, rough=0.05, emit=0.12)
WATER = MA((0.1, 0.35, 0.95), 0.7, rough=0.02, emit=0.3)
FROST = MA((0.92, 0.97, 1.0), 0.95, rough=0.3, emit=0.4)
STR = M((0.95, 0.3, 0.3), rough=0.6, coat=0.1)
ROD = M((0.75, 0.5, 0.28), rough=0.5, coat=0.3)
SALT = M((1.0, 1.0, 1.0), rough=0.4, emit=0.3)
CAP = M((0.7, 0.74, 0.8), rough=0.25, coat=0.8)

plate = C.empty('plate', None, (TX, TY, TOP))
C.sphere('p', (0, 0, 0.015), (0.34, 0.34, 0.02), PLATE, plate, 48)
C.sphere('rim', (0, 0, 0.03), (0.36, 0.36, 0.012), PLATE, plate, 48)
CS = 0.3
CZ = TOP + 0.04 + CS / 2
CT = TOP + 0.04 + CS
cube = C.empty('cube', None, (TX, TY, CZ))
C.rounded_box('c', (0, 0, 0), (CS, CS, CS), 0.05, ICE, cube)
for k in range(5):
    C.sphere('bub', (rnd.uniform(-0.08, 0.08), rnd.uniform(-0.08, 0.08), rnd.uniform(-0.08, 0.08)), (0.015, 0.015, 0.015), FROST, cube, 10)

H = 0.38
line = C.empty('line', None, (TX, TY, CT + 0.5))
C.tube('v', [(0, 0, 0.004), (0, 0, H)], 0.007, STR, line)
C.tube('h', [(-0.13, 0, 0.006), (0.13, 0, 0.006)], 0.007, STR, line)
rod = C.empty('rod', line, (0, 0, H))
C.tube('r', [(0, 0, 0), (-0.42, 0.5, -0.12)], 0.018, ROD, rod)

film = C.empty('film', cube, (0, 0, CS / 2 + 0.003))
C.sphere('f', (0, 0, 0), (0.12, 0.05, 0.006), WATER, film, 24)
grains = C.empty('grains', cube, (0, 0, CS / 2 + 0.01))
GR = []
for k in range(16):
    g = C.sphere('g', (rnd.uniform(-0.1, 0.1), rnd.uniform(-0.035, 0.035), 0.0), (0.014, 0.014, 0.012), SALT, grains, 8)
    GR.append(g)
frost = C.empty('frost', cube, (0, 0, CS / 2 + 0.008))
for k in range(12):
    x = -0.11 + k * 0.02
    C.sphere('fr', (x, rnd.uniform(-0.01, 0.01), 0.0), (0.02, 0.028, 0.016), FROST, frost, 12)

shaker = C.empty('shaker', None, (TX + 0.05, TY - 0.05, CT + 0.38))
C.rounded_box('b', (0, 0, 0), (0.12, 0.12, 0.2), 0.03, MA((0.9, 0.95, 1.0), 0.5, rough=0.05), shaker)
C.rounded_box('in', (0, 0, -0.03), (0.1, 0.1, 0.12), 0.02, SALT, shaker)
C.sphere('cap', (0, 0, 0.11), (0.07, 0.07, 0.04), CAP, shaker, 24)
glyph('SAL', 0.06, 0.006, M((0.04, 0.14, 0.55), rough=0.4, emit=0.2), shaker, (0, -0.064, -0.02))

S0 = F['l2'] + 4
K(shaker, 'scale', 0, (0, 0, 0))
T.pop_in(shaker, S0, 1.0, 8)
K(shaker, 'rotation_euler', S0 + 8, (0, 0, 0))
for k in range(3):
    f = S0 + 14 + k * 10
    K(shaker, 'rotation_euler', f, (0, math.radians(-150), 0))
    K(shaker, 'rotation_euler', f + 5, (0, math.radians(-125), 0))
K(shaker, 'rotation_euler', S0 + 50, (0, 0, 0))
T.pop_out(shaker, S0 + 58, 1.0, 6)
K(grains, 'scale', 0, (0, 0, 0))
K(grains, 'scale', S0 + 15, (0, 0, 0))
K(grains, 'scale', S0 + 40, (1, 1, 1))
WT0 = F['l2'] + 70
K(film, 'scale', 0, (0, 0, 0))
K(film, 'scale', WT0, (0, 0, 0))
K(film, 'scale', WT0 + 30, (1, 1, 1))
K(frost, 'scale', 0, (0, 0, 0))

UP = CT + 0.42
L1 = F['l1'] + 20
P2a = F['p2'] + 8
LIFT = F['p3'] + 26
DOWN = F['l3'] - 22
K(line, 'location', 0, (TX, TY, UP))
K(line, 'location', L1, (TX, TY, UP))
K(line, 'location', L1 + 20, (TX, TY, CT))
K(line, 'location', P2a, (TX, TY, CT))
K(line, 'location', P2a + 12, (TX, TY, CT + 0.3))
K(line, 'location', F['l2'] - 14, (TX, TY, CT + 0.3))
K(line, 'location', F['l2'], (TX, TY, CT))
K(line, 'location', LIFT, (TX, TY, CT))
K(line, 'location', LIFT + 26, (TX, TY, CT + 0.45))
K(line, 'location', DOWN, (TX, TY, CT + 0.45))
K(line, 'location', DOWN + 16, (TX, TY, CT))
K(cube, 'location', LIFT, (TX, TY, CZ))
K(cube, 'location', LIFT + 26, (TX, TY, CZ + 0.45))
K(cube, 'location', DOWN, (TX, TY, CZ + 0.45))
K(cube, 'location', DOWN + 16, (TX, TY, CZ))
for f, a in ((LIFT + 26, 0), (LIFT + 34, 5), (LIFT + 42, -4), (LIFT + 50, 2), (LIFT + 58, 0)):
    K(cube, 'rotation_euler', f, (0, math.radians(a), 0))

EX = F['l3'] + 8
K(film, 'scale', EX, (1, 1, 1))
K(film, 'scale', EX + 14, (1.4, 1.6, 1.4))
K(film, 'scale', EX + 60, (1.4, 1.6, 1.4))
K(film, 'scale', EX + 80, (0, 0, 0))
K(frost, 'scale', EX + 60, (0, 0, 0))
K(frost, 'scale', EX + 80, (1, 1, 1))
K(grains, 'scale', EX + 40, (1, 1, 1))
K(grains, 'scale', EX + 70, (0.6, 0.6, 0.6))


def label(txt, rgb, loc, w, f_in, f_out, h=0.27, sz=0.2):
    e = C.empty('lab', None, loc)
    C.rounded_box('card', (0, 0, 0), (w, 0.03, h), 0.5, M((1.0, 0.98, 0.94), rough=0.5, coat=0.3, emit=0.15), e)
    glyph(txt, sz, 0.012, M(rgb, rough=0.35, coat=0.5, emit=0.15), e, (0, -0.022, -0.004))
    T.pop_in(e, f_in, 1.0, 8)
    T.pop_out(e, f_out, 1.0, 6)
    return e


BC, OC, GC = (0.04, 0.14, 0.55), (0.7, 0.2, 0.02), (0.05, 0.42, 0.15)
LY, LZ = TY - 0.42, CT + 0.5
label('PASO 1: HILO ENCIMA', BC, (0, LY, LZ), 0.85, F['l1'] + 8, F['p2'] - 2, 0.15, 0.07)
label('¡SE ESCAPA!', OC, (0, LY, LZ), 0.7, P2a + 10, F['l2'] - 4, 0.17, 0.1)
label('PASO 2: UNA PIZCA DE SAL', BC, (0, LY, LZ), 0.9, S0 + 2, WT0 - 4, 0.15, 0.06)
label('PASO 3: ESPERAR', BC, (0, LY, LZ), 1.1, WT0, F['p3'] - 2, 0.22, 0.12)
label('PASO 4: TIRAR DESPACIO', BC, (0, LY, LZ + 0.42), 1.3, F['p3'] + 2, LIFT + 30, 0.22, 0.11)
label('¡PESCADO!', GC, (0, LY, LZ + 0.42), 0.85, LIFT + 34, DOWN - 4, 0.24, 0.14)
label('LA SAL DERRITE UN POQUITO', OC, (0, TY - 0.32, CT + 0.24), 0.8, EX + 4, EX + 62, 0.12, 0.052)
label('EL AGUA SE VUELVE A HELAR', BC, (0, TY - 0.32, CT + 0.24), 0.8, EX + 66, F['p4'] - 4, 0.12, 0.052)
label('CON UN ADULTO', GC, (0, TY - 0.45, CT + 0.62), 1.05, F['p4'] + 4, TOTAL + 10, 0.22, 0.13)

pimo = make('pimo', 1.1)
luma = make('luma', 1.3)
dress(pimo, 'pimo', COSTUME, 2)
dress(luma, 'luma', COSTUME, 0)
spawn('play_step', 0, 7203, 'fresh', (-0.62, -0.8, Z0), 1.1, 0)
PM = Vector((-0.62, -0.84, Z0 + 0.235 * 1.1))
LM = Vector((0.68, -0.95, Z0))
T.place(pimo, 0, PM)
T.turn(pimo, 0, 22)
T.place(luma, 0, LM)
T.turn(luma, 0, -30)
gesture(pimo, 'hops', F['p1'] + 40)
T.arm(pimo, 'R', 0, fwd=-60, out=30)
T.arm(pimo, 'R', TOTAL - 50, fwd=-60, out=30)
T.rest_arm(pimo, 'R', TOTAL - 46)
T.arm(luma, 'R', F['l2'], 0, None)
T.arm(luma, 'R', F['l2'] + 6, fwd=-95, out=35)
T.arm(luma, 'R', F['l2'] + 56, fwd=-95, out=35)
T.rest_arm(luma, 'R', F['l2'] + 64)
gesture(pimo, 'hops', LIFT + 30)
gesture(luma, 'breathe', F['l3'] + 4)
gesture(pimo, 'hops', F['p4'] + 4)
C.wave(pimo, 'L', TOTAL - 44, cycles=2, period=8)
C.wave(luma, 'L', TOTAL - 44, cycles=2, period=8)

OP = ((0.1, -2.55, 1.2), (0.0, -1.2, 1.05), 24)
W = ((0.0, -4.1, 1.55), (0.0, -1.2, 1.0), 21)
CB = ((0.0, -2.8, 1.35), (0.0, TY, CT + 0.18), 25)
CL = ((0.0, -3.4, 1.5), (0.0, TY, CT + 0.35), 23)
EXP = ((0.0, -2.75, 1.5), (0.0, TY, CT + 0.06), 30)
for a, b, pose in ((0, 40, OP), (44, F['l1'] - 2, W), (F['l1'], F['l2'] + 64, CB), (F['l2'] + 66, F['p3'] - 2, W),
                   (F['p3'], DOWN - 2, CL), (DOWN, F['p4'] - 4, EXP), (F['p4'] - 2, TOTAL - 1, W)):
    camkey(a, pose)
    camkey(b, pose)

T.lines(EID, LINES)
T.blinks(pimo, (50, 170, 320, 470, 600, 760, 900))
T.blinks(luma, (80, 210, 360, 520, 680, 820, 980))
