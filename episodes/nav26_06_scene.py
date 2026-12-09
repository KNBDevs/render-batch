from stage import *
import random
import ep_tools as T
from props.lib import auto_dress, M
from props.costumes import dress
from episodes.nav_look import winter, snow
from episodes.nav26_06_plan import *
from episodes import nav_kit as N
EID = 'nav26_06'
Z0 = 0.08
auto_dress(EID, ENV)
winter()
snow(TOTAL, n=60, speed=0.009)
F = {l[0]: l[3] for l in LINES}
D = {l[0]: int(T.dur(f'ep_{EID}_{l[0]}', l[2]) * FPS) for l in LINES}

AX, AY = 0.55, 0.85
tree = N.abeto((AX, AY, Z0), 2512, 30, 2)
tree.scale = (1.3, 1.3, 1.3)
g1, _ = N.gift((AX - 0.45, AY - 0.55, Z0), (0.75, 0.12, 0.14), (1.0, 0.85, 0.3), (0.42, 0.36, 0.3))
N.show(g1, F['m2'] + 14)
g2, _ = N.gift((AX + 0.35, AY - 0.6, Z0), (0.12, 0.4, 0.75), (1.0, 0.95, 0.9), (0.32, 0.3, 0.26))
N.show(g2, F['m2'] + 22)

WOOD = M((0.55, 0.34, 0.2), rough=0.6, coat=0.3)
CX, CY = -0.8, 0.7
C.rounded_box('stand', (CX, CY, Z0 + 0.3), (0.95, 0.4, 0.6), 0.04, WOOD, None)
TOPZ = Z0 + 0.6
c24 = N.calendar((CX - 0.24, CY, TOPZ), '24', 'DIC', 1.2, 24)
N.show(c24, F['o1'] + 10, None, 1.2)
c25 = N.calendar((CX + 0.18, CY - 0.05, TOPZ), '25', 'DIC', 1.7, 25)
N.show(c25, F['t1'] + 14, None, 1.7)
N.ring((CX + 0.18, CY - 0.18, TOPZ + 0.4), F['t3'] + 30, N.RED, 0.2)

GOLD = M((1.0, 0.78, 0.22), rough=0.25, coat=0.8, emit=0.2)
GEMS = [(0.85, 0.12, 0.18), (0.15, 0.45, 0.85), (0.1, 0.6, 0.3)]
for k, x in enumerate((-0.35, 0.0, 0.35)):
    cr = C.empty('corona', None, (x, -1.75, 2.35))
    C.lathe('c', [(0.0, 0.1), (0.1, 0.1), (0.1, 0.092), (0.01, 0.092)], GOLD, cr, segs=40)
    for j in range(5):
        a = 2 * math.pi * j / 5
        C.sphere('p', (0.1 * math.cos(a), 0.1 * math.sin(a), 0.13), (0.022, 0.022, 0.04), GOLD, cr, 10)
    C.sphere('gem', (0, -0.1, 0.05), (0.025, 0.012, 0.025), M(GEMS[k], rough=0.2, coat=0.9, emit=0.3), cr, 12)
    cr.rotation_euler = (math.radians(12), 0, 0)
    N.show(cr, F['t2'] + 20 + 6 * k, F['o2'] - 2, 1.4)

B, O, G, R = N.BLUE, N.ORANGE, N.GREEN, N.RED
N.label('¡FELIZ NAVIDAD!', R, (0.0, -1.75, 2.1), 1.15, F['m1'] + 14, F['t1'] - 4, 0.26, 0.14)
N.label('25 DE DICIEMBRE', B, (CX + 0.05, CY - 0.45, 1.85), 1.05, F['t1'] + 40, F['o1'] - 4, 0.22, 0.11)
N.label('DESPUÉS DE NOCHEBUENA', O, (CX + 0.05, CY - 0.45, 1.85), 1.3, F['o1'] + 34, F['m2'] - 4, 0.2, 0.09)
N.label('PAPÁ NOEL', R, (AX - 0.05, AY - 0.95, 1.05), 0.8, F['m2'] + 30, F['t2'] - 4, 0.22, 0.12)
N.label('LOS REYES MAGOS', B, (0.0, -1.75, 2.08), 1.1, F['t2'] + 30, F['o2'] - 4, 0.22, 0.11)
N.label('6 DE ENERO', O, (0.0, -1.75, 1.85), 0.8, F['t2'] + 46, F['o2'] - 4, 0.2, 0.11)
N.label('CADA CASA', B, (0.0, -1.75, 2.12), 0.85, F['o2'] + 6, F['m3'] - 4, 0.24, 0.13)
N.label('SU COSTUMBRE', O, (0.0, -1.75, 1.88), 0.95, F['o2'] + 22, F['m3'] - 4, 0.22, 0.12)
N.label('¡JUNTOS!', G, (0.0, -1.75, 2.1), 0.75, F['m3'] + 20, F['t3'] - 4, 0.26, 0.15)
N.label('NAVIDAD', R, (CX + 0.05, CY - 0.45, 2.02), 0.85, F['t3'] + 14, TOTAL + 10, 0.24, 0.13)
N.label('25 DE DICIEMBRE', B, (CX + 0.05, CY - 0.45, 1.8), 1.05, F['t3'] + 30, TOTAL + 10, 0.2, 0.1)

moki = make('moki', 1.3)
tuki = make('tuki', 1.4)
bolita = make('bolita', 1.2)
dress(moki, 'moki', COSTUME, 0)
dress(tuki, 'tuki', COSTUME, 1)
dress(bolita, 'bolita', COSTUME, 2)
MK, TK, BL = Vector((-0.8, -1.25, Z0)), Vector((0.0, -1.45, Z0)), Vector((0.78, -1.25, Z0))
T.place(moki, 0, MK)
T.turn(moki, 0, 20)
T.place(tuki, 0, TK)
T.place(bolita, 0, BL)
T.turn(bolita, 0, -20)
gesture(moki, 'hops', F['m1'] + 4)
C.wave(moki, 'R', F['m1'] + 20, cycles=2, period=9)
T.turn(tuki, F['t1'], 30)
T.arm(tuki, 'R', F['t1'] + 10, fwd=-80, out=40)
T.rest_arm(tuki, 'R', F['t1'] + 70)
T.turn(tuki, F['t1'] + 80, 0)
gesture(bolita, 'bounce', F['o1'] + 4)
T.turn(moki, F['m2'], 45)
T.arm(moki, 'L', F['m2'] + 10, fwd=-80, out=30)
T.rest_arm(moki, 'L', F['m2'] + 60)
T.turn(moki, F['m2'] + 70, 20)
gesture(tuki, 'sway', F['t2'] + 4)
gesture(bolita, 'breathe', F['o2'] + 4)
T.place(moki, F['m3'], MK)
T.place(moki, F['m3'] + 20, Vector((-0.6, -1.3, Z0)))
T.place(bolita, F['m3'], BL)
T.place(bolita, F['m3'] + 20, Vector((0.6, -1.3, Z0)))
gesture(moki, 'hops', F['m3'] + 24)
gesture(bolita, 'hops', F['m3'] + 28)
gesture(tuki, 'hops', F['t3'] + D['t3'] - 10)
for ch, side in ((moki, 'R'), (tuki, 'L'), (bolita, 'L')):
    C.wave(ch, side, TOTAL - 44, cycles=2, period=9)

OP = ((AX + 0.1, -1.0, 1.5), (AX, AY, 1.3), 24)
W = ((0.0, -4.6, 1.6), (0.0, -0.6, 1.2), 22)
CAL = ((CX + 0.05, -1.6, 2.2), (CX + 0.05, CY, 1.3), 26)
TR = ((AX + 0.1, -1.6, 1.9), (AX - 0.05, AY - 0.5, 0.65), 28)
TK_ = ((0.0, -4.0, 1.75), (0.0, -1.0, 1.45), 23)
for a, b, pose in ((0, 44, OP), (48, F['t1'] - 4, W), (F['t1'] - 2, F['m2'] - 4, CAL), (F['m2'] - 2, F['t2'] - 4, TR),
                   (F['t2'] - 2, F['m3'] - 4, TK_), (F['m3'] - 2, F['t3'] - 4, W), (F['t3'] - 2, TOTAL - 50, CAL),
                   (TOTAL - 48, TOTAL - 1, W)):
    camkey(a, pose)
    camkey(b, pose)

T.lines(EID, LINES)
T.blinks(moki, (60, 190, 340, 480, 620, 760, 880))
T.blinks(tuki, (90, 230, 380, 530, 680, 830))
T.blinks(bolita, (120, 270, 420, 570, 720, 870))
