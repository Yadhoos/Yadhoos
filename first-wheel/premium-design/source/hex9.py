"""Hexagon ceiling lights reflected on the clean car, then every colour and finish. Usage: hex9.py [outdir]"""
import sys
import cv2
import numpy as np
from PIL import Image
OUT = sys.argv[1] if len(sys.argv) > 1 else None
src = open('wrap.py').read()
src = src[:src.index("if __name__=='__main__':")].replace("'../gm/shop.jpg'", "'shop-clean.png'")
for a, b in (("(L-.36)/.20", "(L-.27)/.17"), ("np.clip(d-.02,0,1)**1.15", "np.clip(d-.075,0,1)**1.1"), ("**6)[...,None]*.02+.002", "**6)[...,None]*.008+.001")):
    assert src.count(a) == 1, a
    src = src.replace(a, b)
exec(src)
Pt = lambda p: (np.array(p) + [60, 930]).astype(np.float32)      # points read off the 1:1 preview
SS = 2


def comb(tw, th, R, lw, ox=0, oy=0, gap=.07):
    """honeycomb of light tubes with small joints, flat"""
    t = np.zeros((th, tw), np.float32)
    dx, dy = R * 1.5, R * np.sqrt(3)
    for i in range(-1, int(tw / dx) + 2):
        for j in range(-1, int(th / dy) + 2):
            cx, cy = ox + i * dx, oy + j * dy + (i % 2) * dy / 2
            v = [(cx + R * np.cos(a), cy + R * np.sin(a)) for a in np.arange(6) * np.pi / 3]
            for k in range(3):
                a, b = np.array(v[k]), np.array(v[(k + 1) % 6])
                a, b = a + (b - a) * gap, b - (b - a) * gap
                cv2.line(t, tuple(int(q * 16) for q in a), tuple(int(q * 16) for q in b), 1.0, lw, cv2.LINE_AA, 4)
    return t


def lay(tex, quad, bend, y0, y1, x0, x1):
    """put a flat texture on a surface: perspective from the four corners, then bend(u, v) for the curve"""
    th, tw = tex.shape
    Q = Pt(quad)
    M = cv2.getPerspectiveTransform(Q, np.float32([(0, 0), (1, 0), (1, 1), (0, 1)]))
    ys, xs = np.mgrid[y0 * SS:y1 * SS, x0 * SS:x1 * SS].astype(np.float32)
    xs, ys = (xs + .5) / SS, (ys + .5) / SS
    d = M[2, 0] * xs + M[2, 1] * ys + M[2, 2]
    u, v = (M[0, 0] * xs + M[0, 1] * ys + M[0, 2]) / d, (M[1, 0] * xs + M[1, 1] * ys + M[1, 2]) / d
    a, b = bend(u, v)
    r = cv2.remap(tex, (a * tw).astype(np.float32), (b * th).astype(np.float32), cv2.INTER_LINEAR, borderValue=0)
    o = np.zeros((H, W), np.float32)
    o[y0:y1, x0:x1] = cv2.resize(r, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    uu, vv = np.zeros((H, W), np.float32), np.zeros((H, W), np.float32)
    uu[y0:y1, x0:x1] = u[::SS, ::SS]
    vv[y0:y1, x0:x1] = v[::SS, ::SS]
    return o, uu, vv


def mask(p, s=2.0):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [Pt(p).astype(np.int32)], 255)
    return cv2.GaussianBlur(m, (0, 0), s).astype(np.float32) / 255


S = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
# bonnet: a gentle crown, a step at the raised centre, and lines that gather towards the wings
hood = [(400, 292), (1190, 284), (1518, 412), (538, 412)]


def bend_hood(u, v):
    c = u - .5
    a = .5 + c * (1 + .55 * c * c * 4 * .5)
    step = .035 * (S(.17, .23, u) - S(.80, .86, u))
    return a + step * .25, v * .92 + .30 * c * c + step


hd, hu, hv = lay(comb(3200, 1500, 262, 25, 120, 60), hood, bend_hood, 1190, 1375, 440, 1600)
hm = mask([(404, 298), (640, 276), (900, 272), (1120, 282), (1250, 306), (1420, 345), (1490, 378), (1514, 404), (1300, 422), (940, 424), (700, 412), (545, 398)], 3) * B * C
hd = hd * hm * (.42 + .58 * S(.02, .5, hv)) * S(0, .05, hu) * S(1, .95, hu)
# windscreen: larger, curved with the glass, fading into the cabin low down
gl = [(392, 45), (985, 66), (1170, 290), (408, 292)]
wd, wu, wv = lay(comb(2600, 1400, 330, 19, 40, 150), gl, lambda u, v: (u + .10 * (u - .5) ** 3, v * .95 + .34 * (u - .5) ** 2 - .03), 955, 1235, 440, 1240)
wm = mask([(402, 52), (640, 46), (900, 54), (978, 66), (1030, 110), (1090, 185), (1158, 278), (1040, 268), (800, 266), (560, 276), (416, 286)], 2.5)
wd = cv2.GaussianBlur(wd, (0, 0), 2.6) * 1.2 * wm * (.18 + .82 * S(.9, .05, wv)) * .5
# front wing, over the wheel
wg = [(330, 285), (560, 405), (600, 560), (330, 470)]
fd, fu, fv = lay(comb(1500, 1100, 205, 22, 30, 80), wg, lambda u, v: (u, v + .18 * u * u), 1205, 1500, 380, 670)
fm = mask([(410, 335), (536, 408), (580, 500), (604, 548), (540, 560), (490, 528), (430, 506), (400, 430)], 9) * B * C
fd = fd * fm * 0
# no two tubes look equally bright on a curved panel
yy2, xx2 = np.mgrid[0:H, 0:W].astype(np.float32)
hd = hd * (.72 + .28 * np.sin(xx2 / 97 + yy2 / 41) * np.cos(xx2 / 233 - yy2 / 77)) * 1.12
ref = np.minimum(cv2.GaussianBlur(hd, (0, 0), 2.4) * 1.3, .42) + cv2.GaussianBlur(fd, (0, 0), 2.0)   # a soft sheen, not drawn lines
halo = lambda r: r + .20 * cv2.GaussianBlur(r, (0, 0), 6) + .16 * cv2.GaussianBlur(r, (0, 0), 20)
solid = np.clip((lum - .035) / .06, 0, 1)                # leaves the badge letters alone
gloss = halo(ref) * np.maximum(solid, 1 - B)
soft = cv2.GaussianBlur(ref, (0, 0), 11) * solid
glass = halo(wd)
cool = np.array([1.0, .985, .95], np.float32)            # very slightly cool white (BGR)
_comp = comp
# bright slivers left along the glass, the roof and the bonnet lip
RIM = np.zeros((H, W), np.uint8)
for p in ([(1055, 85), (1145, 175), (1220, 240), (1284, 328)], [(396, 337), (600, 322), (950, 311), (1180, 318), (1280, 328)], [(392, 62), (700, 57), (1055, 84)], [(970, 488), (1300, 485), (1590, 480)], [(386, 62), (392, 336)], [(470, 340), (690, 336)], [(1130, 326), (1200, 328)], [(150, 122), (390, 50)]):
    cv2.polylines(RIM, [np.array([(x / 1.1125 + 100, y / 1.1125 + 920) for x, y in p], np.int32)], False, 255, 17, cv2.LINE_AA)
RIM = cv2.GaussianBlur(RIM, (0, 0), 2).astype(np.float32) / 255 * (1 - M)


def make(name, col, matte):
    global rest
    base = rest
    p = None if name == 'white' and not matte else recolor(col, matte)
    r0 = rest * (1 - M[..., None]) + p * M[..., None] if p is not None else rest
    if name != 'white':
        r0 = r0 * (1 - RIM[..., None]) + np.minimum(r0, .030 + .16 * r0) * RIM[..., None]
    add = glass[..., None] * cool * .021
    if matte:
        tint = np.array([int(col[i:i + 2], 16) / 255 for i in (5, 3, 1)], np.float32) ** 2.2
        add = add + soft[..., None] * (tint * .75 + .055)
    else:
        k = np.array([int(col[i:i + 2], 16) / 255 for i in (5, 3, 1)], np.float32) ** 2.2
        k = .30 + .70 * k / k.max()                  # the light picks up the paint colour, so orange never turns pink
        add = add + gloss[..., None] * k * {'white': .15, 'black': .045, 'grey': .10, 'green': .055, 'blue': .075}.get(name, .13) * .62
        if name == 'white':
            r0 = r0 * .93
    keep, rest = rest, r0 + add
    o = _comp(None)
    rest = keep
    return o


J = [('white', '#E4E4E1'), ('black', '#0B0C0E'), ('grey', '#6A6E73'), ('orange', '#F05A05'), ('blue', '#1C4C96'), ('green', '#0B4A34')]
T = {}
for n, c in J:
    for mt in (0, 1):
        cc = {'black': '#17181A'}.get(n, c) if mt else c
        T[n, mt] = make(n, cc, mt)
        if OUT:
            Image.fromarray(T[n, mt][..., ::-1]).save(f"{OUT}/img/w-{n}-{'matte' if mt else 'gloss'}.webp", quality=82, method=5)
SW = (745, 535, 871, 625)                                # the bit of bonnet used for the small samples
sp = Image.new('RGB', (168 * 6, 240))
for i, (n, _) in enumerate(J):
    for k in (0, 1):
        sp.paste(Image.fromarray(T[n, k][..., ::-1]).crop(SW).resize((168, 120), 1).point(lambda v: min(255, int(v * 1.2 + 6))), (i * 168, k * 120))
if OUT:
    sp.save(OUT + '/img/paint.webp', quality=90)
g = lambda n, k: cv2.resize(T[n, k], (950, 702), interpolation=cv2.INTER_AREA)[90:620]
v = np.vstack([np.hstack([g('orange', 0), g('black', 0)]), np.hstack([g('white', 0), g('blue', 1)])])
cv2.imwrite('v.png', v)
sp.save('v3.png')
