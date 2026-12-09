from stage import *
import ep_tools as T
from props.lib import auto_dress, M
from props.costumes import dress
from episodes.nav_look import winter
from episodes.edu_03_plan import *
from episodes import nav_kit as N
EID = 'edu_03'
Z0 = 0.08
auto_dress(EID, ENV)
winter()
F = {l[0]: l[3] for l in LINES}
D = {l[0]: int(T.dur(f'ep_{EID}_{l[0]}', l[2]) * FPS) for l in LINES}

GX, GY = 0.0, -1.3
gift, lid = N.gift((GX, GY, Z0), (0.78, 0.13, 0.15), (1.0, 0.85, 0.3), (0.62, 0.5, 0.42))
N.show(gift, 2, None, 1.0)
LO = F['o2'] - 8
K(lid, 'location', LO, (0, 0, 0.42))
K(lid, 'rotation_euler', LO, (0, 0, 0))
K(lid, 'location', LO + 12, (0.42, 0.05, 0.12))
K(lid, 'rotation_euler', LO + 12, (0, math.radians(70), 0))

WOOL = M((0.96, 0.92, 0.84), rough=0.85)
STR = M((0.75, 0.16, 0.18), rough=0.85)
TOE = M((0.2, 0.45, 0.75), rough=0.85)
socks = C.empty('calcetines', None, (GX, GY, Z0 + 0.15))
for k, x in enumerate((-0.12, 0.12)):
    s = C.empty(f'sock{k}', socks, (x, 0, 0), (0, math.radians(-8 if k else 8), 0))
    C.tube('leg', [(0, 0, 0.12), (0, 0, 0.42)], 0.085, WOOL, s)
    for z in (0.2, 0.3, 0.4):
        C.tube('band', [(0, 0, z - 0.02), (0, 0, z + 0.02)], 0.09, STR, s)
    C.tube('heel', [(0, 0, 0.12), (0, -0.05, 0.05), (0, -0.2, 0.04)], 0.085, WOOL, s)
    C.sphere('toe', (0, -0.22, 0.045), (0.09, 0.07, 0.07), TOE, s, 20)
N.show(socks, LO + 14, None, 1.0)
K(socks, 'location', 0, (GX, GY + 0.12, Z0 - 0.06))
K(socks, 'location', LO + 10, (GX, GY + 0.12, Z0 - 0.06))
K(socks, 'location', LO + 30, (GX, GY - 0.05, Z0 + 0.5))
K(socks, 'location', F['p1'] - 30, (GX, GY - 0.05, Z0 + 0.5))
K(socks, 'location', F['p1'] - 6, (-0.45, GY - 0.2, Z0 + 0.45))

YEL = M((1.0, 0.82, 0.25), rough=0.35, coat=0.6, emit=0.15)
INK = M((0.2, 0.15, 0.12), rough=0.4)


def emoji(loc, f0, f1, happy):
    e = C.empty('emoji', None, loc)
    C.sphere('f', (0, 0, 0), (0.16, 0.04, 0.16), YEL, e, 32)
    for x in (-0.055, 0.055):
        C.sphere('eye', (x, -0.04, 0.04), (0.022, 0.01, 0.03 if not happy else 0.022), INK, e, 12)
    if happy:
        C.tube('m', [(-0.07, -0.04, -0.04), (-0.03, -0.042, -0.075), (0.03, -0.042, -0.075), (0.07, -0.04, -0.04)], 0.012, INK, e)
    else:
        C.sphere('o', (0, -0.04, -0.06), (0.03, 0.01, 0.035), INK, e, 16)
    return N.show(e, f0, f1, 1.0)


HEART = M((0.92, 0.22, 0.35), rough=0.3, coat=0.7, emit=0.3)


def heart(loc, f0, f1, s=1.0):
    h = C.empty('heart', None, loc)
    for sx in (-1, 1):
        C.sphere('lobe', (sx * 0.055, 0, 0.04), (0.07, 0.04, 0.07), HEART, h, 20)
    C.sphere('tip', (0, 0, -0.03), (0.07, 0.04, 0.09), HEART, h, 20, rot=(0, math.radians(45), 0))
    return N.show(h, f0, f1, s)


B, O, G, R = N.BLUE, N.ORANGE, N.GREEN, N.RED
N.label('¿CÓMO TE SIENTES?', B, (0.0, -1.75, 2.1), 1.2, F['p1'] + 12, F['o3'] - 4, 0.26, 0.13)
N.label('SORPRENDIDA', O, (-0.15, -1.75, 2.12), 0.95, F['o3'] + 6, F['o4'] - 4, 0.22, 0.11)
emoji((-0.8, -1.75, 2.12), F['o3'] + 6, F['o4'] - 4, False)
N.label('CONTENTA', G, (-0.15, -1.75, 1.84), 0.8, F['o3'] + 44, F['o4'] - 4, 0.22, 0.11)
emoji((-0.8, -1.75, 1.84), F['o3'] + 44, F['o4'] - 4, True)
N.label('¡GRACIAS!', R, (0.0, -1.75, 2.1), 0.85, F['o4'] + 8, F['b2'] - 4, 0.26, 0.15)
N.label('PIES CALENTITOS', O, (0.0, -1.75, 1.84), 1.0, F['o4'] + 50, F['b2'] - 4, 0.2, 0.1)
N.label('PENSANDO EN TI', B, (0.25, -1.75, 2.1), 1.0, F['b2'] + 30, F['p2'] - 4, 0.24, 0.12)
heart((0.85, -1.6, 1.6), F['b2'] + 20, F['p2'] - 4, 1.2)
N.label('DAMOS LAS GRACIAS', R, (0.0, -1.75, 2.12), 1.2, F['p2'] + 10, TOTAL + 10, 0.24, 0.12)
N.label('POR EL CARIÑO', B, (0.0, -1.75, 1.86), 1.0, F['p2'] + 30, TOTAL + 10, 0.22, 0.12)
heart((0.0, -1.3, 1.25), F['p2'] + 40, None, 1.4)

bolita = make('bolita', 1.2)
bopi = make('bopi', 1.15)
pimo = make('pimo', 1.3)
dress(bolita, 'bolita', COSTUME, 0)
dress(bopi, 'bopi', COSTUME, 1)
dress(pimo, 'pimo', COSTUME, 2)
T.place(bolita, 0, Vector((-0.8, -1.2, Z0)))
T.turn(bolita, 0, 25)
T.place(bopi, 0, Vector((0.8, -1.2, Z0)))
T.turn(bopi, 0, -25)
T.place(pimo, 0, Vector((0.0, -0.3, Z0)))
gesture(bolita, 'hops', F['o1'] + 4)
T.arm(bopi, 'R', F['b1'] + 6, fwd=-80, out=40)
T.rest_arm(bopi, 'R', F['b1'] + 50)
T.arm(bolita, 'L', LO - 6, fwd=-70, out=30)
T.rest_arm(bolita, 'L', LO + 20)
gesture(pimo, 'bounce', F['p1'] + 4)
gesture(bolita, 'breathe', F['o3'] + 4)
gesture(bolita, 'hops', F['o3'] + 44)
T.turn(bolita, F['o4'], 50)
T.arm(bolita, 'R', F['o4'] + 40, fwd=-70, out=20)
T.rest_arm(bolita, 'R', F['o4'] + 100)
T.turn(bolita, F['o4'] + 110, 25)
gesture(bopi, 'sway', F['b2'] + 4)
gesture(pimo, 'hops', F['p2'] + 4)
for ch, side in ((bolita, 'R'), (bopi, 'L'), (pimo, 'R')):
    C.wave(ch, side, TOTAL - 44, cycles=2, period=9)

OP = ((0.0, -2.7, 0.95), (GX, GY, 0.4), 26)
W = ((0.0, -4.6, 1.6), (0.0, -0.6, 1.1), 22)
GF = ((0.0, -3.0, 1.35), (GX, GY, 0.65), 26)
BO = ((-0.45, -4.0, 1.6), (-0.55, -1.2, 1.25), 24)
for a, b, pose in ((0, 40, OP), (44, LO - 6, W), (LO - 4, F['p1'] - 4, GF), (F['p1'] - 2, F['o3'] - 4, W),
                   (F['o3'] - 2, F['o4'] - 4, BO), (F['o4'] - 2, TOTAL - 1, W)):
    camkey(a, pose)
    camkey(b, pose)

T.lines(EID, LINES)
T.blinks(bolita, (60, 190, 340, 480, 620, 760))
T.blinks(bopi, (90, 230, 380, 530, 680, 800))
T.blinks(pimo, (120, 270, 420, 570, 720))
