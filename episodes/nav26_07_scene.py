from stage import *
import random
import ep_tools as T
from props.lib import spawn, auto_dress, M
from props.costumes import dress
from episodes.nav_look import winter
from episodes.nav26_07_plan import *
from episodes import nav_kit as N
EID = 'nav26_07'
Z0 = 0.08
auto_dress(EID, ENV)
winter(dusk=True)
F = {l[0]: l[3] for l in LINES}
D = {l[0]: int(T.dur(f'ep_{EID}_{l[0]}', l[2]) * FPS) for l in LINES}
rnd = random.Random(507)

STAR = M((1.0, 0.92, 0.6), rough=0.3, emit=2.5)
for k in range(12):
    s = C.sphere('star', (rnd.uniform(-2.2, 2.2), 3.6, rnd.uniform(2.3, 3.6)), (0.035, 0.035, 0.035), STAR, None, 10)
    N.show(s, 2 + 2 * k, None, 0.035)

WX, WY = -0.75, 0.95
win = N.window((WX, WY, Z0 + 1.05), 1.0, 1.1)
s1 = spawn('tiny_shoes', 0, 51, 'pastel', (WX - 0.25, WY - 0.45, Z0), 3.6, 0)
N.show(s1, F['l2'] + 20, None, 3.6)
s2 = spawn('tiny_shoes', 1, 52, 'pastel', (WX + 0.28, WY - 0.45, Z0), 3.6, 0)
N.show(s2, F['r3'] + 24, None, 3.6)

WOOD = M((0.55, 0.34, 0.2), rough=0.6, coat=0.3)
CX, CY = 0.85, 0.85
C.rounded_box('stand', (CX, CY, Z0 + 0.3), (0.95, 0.4, 0.6), 0.04, WOOD, None)
TOPZ = Z0 + 0.6
c5 = N.calendar((CX - 0.22, CY, TOPZ), '5', 'ENE', 1.4, 5)
N.show(c5, F['l1'] + 20, None, 1.4)
c6 = N.calendar((CX + 0.2, CY - 0.05, TOPZ), '6', 'ENE', 1.7, 6)
N.show(c6, F['l1'] + 30, None, 1.7)
N.ring((CX + 0.2, CY - 0.18, TOPZ + 0.42), F['l3'] + 16, N.RED, 0.2)

TX, TY = 0.0, -0.35
tab = C.empty('mesa', None, (TX, TY, Z0))
C.rounded_box('top', (0, 0, 0.42), (1.1, 0.7, 0.06), 0.02, M((0.97, 0.95, 0.9), rough=0.5), tab)
C.rounded_box('cloth', (0, 0, 0.39), (1.14, 0.74, 0.04), 0.02, M((0.12, 0.4, 0.22), rough=0.6), tab)
for x in (-0.47, 0.47):
    for y in (-0.28, 0.28):
        C.tube('leg', [(x, y, 0), (x, y, 0.38)], 0.03, WOOD, tab)
N.show(tab, F['l3'] - 30, None, 1.0)
spawn('snack_plate', 0, 66, 'pastel', (TX, TY, Z0 + 0.45), 1.6, 0)
ros = N.roscon((TX, TY, Z0 + 0.47), 0.3)
N.show(ros, F['l3'] + 6, None, 1.0)
K(ros, 'rotation_euler', F['l3'] + 6, (0, 0, 0))
K(ros, 'rotation_euler', TOTAL, (0, 0, math.radians(70)))

for k, x in enumerate((-0.35, 0.0, 0.35)):
    cr = N.crown((x, -1.75, 2.35), k)
    N.show(cr, F['r1'] + 30 + 6 * k, F['l1'] + D['l1'] + 6, 1.4)
for k, x in enumerate((-0.35, 0.0, 0.35)):
    cr = N.crown((x, -1.75, 2.35), k)
    N.show(cr, F['r5'] + 20 + 6 * k, None, 1.4)

B, O, G, R = N.BLUE, N.ORANGE, N.GREEN, N.RED
N.label('LOS REYES MAGOS', B, (0.0, -1.75, 2.1), 1.1, F['l1'] + 10, F['l2'] - 4, 0.24, 0.12)
N.label('NOCHE DEL 5 AL 6', O, (CX, CY - 0.3, 1.78), 0.9, F['l1'] + 34, F['l2'] - 4, 0.17, 0.085)
N.label('DE ENERO', B, (CX, CY - 0.3, 1.58), 0.6, F['l1'] + 44, F['l2'] - 4, 0.17, 0.085)
N.label('LOS ZAPATOS', G, (WX + 0.05, WY - 0.5, 1.84), 0.75, F['l2'] + 30, F['r3'] - 4, 0.19, 0.095)
N.label('JUNTO A LA VENTANA', B, (WX + 0.05, WY - 0.5, 1.84), 1.0, F['r3'] + 30, F['l3'] - 34, 0.19, 0.08)
N.label('6 DE ENERO', O, (TX, TY + 0.4, 1.22), 0.8, F['l3'] + 20, F['l4'] - 4, 0.2, 0.11)
N.label('ROSCÓN', R, (TX, TY + 0.4, 1.0), 0.7, F['l3'] + 40, F['l4'] - 4, 0.24, 0.13)
N.label('CADA FAMILIA', B, (0.0, -1.75, 2.12), 0.95, F['l4'] + 6, F['r5'] - 4, 0.24, 0.13)
N.label('A SU MANERA', O, (0.0, -1.75, 1.88), 0.9, F['l4'] + 22, F['r5'] - 4, 0.22, 0.12)
N.label('NOCHE DEL 5 AL 6 DE ENERO', B, (0.0, -1.75, 2.02), 1.45, F['r5'] + 34, TOTAL + 10, 0.2, 0.09)

ruki = make('ruki', 1.35)
luma = make('luma', 1.25)
dress(ruki, 'ruki', COSTUME, 2)
dress(luma, 'luma', COSTUME, 1)
RK, LM = Vector((-1.0, -1.25, Z0)), Vector((1.0, -1.25, Z0))
T.place(ruki, 0, RK)
T.turn(ruki, 0, 20)
T.place(luma, 0, LM)
T.turn(luma, 0, -20)
C.wave(ruki, 'R', F['r1'] + 6, cycles=2, period=9)
gesture(luma, 'breathe', F['l1'] + 4)
T.turn(luma, F['l2'], -45)
T.arm(luma, 'R', F['l2'] + 10, fwd=-70, out=40)
T.rest_arm(luma, 'R', F['l2'] + 70)
T.turn(luma, F['l2'] + 80, -20)
T.turn(ruki, F['r3'], 50)
T.arm(ruki, 'L', F['r3'] + 8, fwd=-80, out=30)
T.rest_arm(ruki, 'L', F['r3'] + 60)
T.turn(ruki, F['r3'] + 70, 20)
gesture(luma, 'sway', F['l3'] + 4)
gesture(ruki, 'hops', F['r4'] + 6)
gesture(luma, 'breathe', F['l4'] + 4)
gesture(ruki, 'bounce', F['r5'] + 6)
for ch, side in ((ruki, 'R'), (luma, 'L')):
    C.wave(ch, side, TOTAL - 44, cycles=2, period=9)

OP = ((-0.3, -3.6, 1.8), (-0.3, -0.4, 1.25), 24)
W = ((0.0, -4.6, 1.6), (0.0, -0.6, 1.2), 22)
WIN = ((WX + 0.05, -1.05, 1.55), (WX, WY, 0.9), 26)
CAL = ((CX - 0.05, -0.75, 1.75), (CX, CY, 0.95), 26)
TB = ((TX, -1.7, 1.6), (TX, TY, 0.7), 26)
for a, b, pose in ((0, 40, OP), (44, F['l1'] + 40, W), (F['l1'] + 42, F['l2'] - 4, CAL), (F['l2'] - 2, F['l3'] - 40, WIN),
                   (F['l3'] - 38, F['r4'] + D['r4'] + 4, TB), (F['r4'] + D['r4'] + 6, F['r5'] - 4, W),
                   (F['r5'] - 2, TOTAL - 1, W)):
    camkey(a, pose)
    camkey(b, pose)

T.lines(EID, LINES)
T.blinks(ruki, (60, 200, 350, 500, 640, 790))
T.blinks(luma, (100, 250, 400, 560, 700, 860))
